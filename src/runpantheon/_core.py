"""What Pantheon and AsyncPantheon share: each request built, the retry decisions, each answer read.

A call is a generator of steps: an ``httpx.Request`` to send (answered with the
``httpx.Response``, or the PantheonError a failed send became), a number of
seconds to sleep, or an awaitable to await (only an async client can). The two
clients only run the steps; every decision is made here, once.
"""

from __future__ import annotations

import inspect
import json
import keyword
import math
import random
import re
import uuid
from collections.abc import Awaitable, Callable, Generator, Mapping
from dataclasses import dataclass, field
from typing import TypeVar, cast
from urllib.parse import quote, urlencode, urlsplit

import httpx

from ._errors import REQUEST_ID_HEADER, PantheonConnectionError, PantheonError, PantheonTimeoutError, error_from_response
from ._generated.operations import OPERATIONS, OperationSpec
from ._version import __version__

T = TypeVar("T")
Step = httpx.Request | float | Awaitable[object]
Steps = Generator[Step, object, T]

DEFAULT_BASE_URL = "https://api.pantheon.run"
DEFAULT_MAX_RETRIES = 2
DEFAULT_TIMEOUT = 60.0
"""Seconds per attempt."""
RETRY_BASE_DELAY = 0.5
"""First backoff step in seconds; each retry doubles it."""
RETRY_MAX_DELAY = 8.0
"""No backoff step is longer than this."""
RETRY_MAX_WAIT = 60.0
"""A ``Retry-After`` longer than this is not waited out: the error goes to the caller, who can schedule it."""
OPTION_NAMES = frozenset({"idempotency_key", "timeout", "max_retries"})
"""The keyword arguments every call takes for itself; every other keyword is a query parameter."""
USER_AGENT = f"runpantheon-python/{__version__}"
API = "Pantheon API"

_HEADER_SAFE = re.compile(r"[\x21-\x7e]+")
_NOT_RETRIED_429_CODES = frozenset({"budget_exhausted"})
"""A 429 a second try cannot fix: the workspace's included usage for the month is spent."""


@dataclass(frozen=True)
class Config:
    base_url: str
    token: str = field(repr=False)
    timeout: float | None
    max_retries: int


# ─── options ──────────────────────────────────────────────────────────────────


def check_count(name: str, value: object) -> int:
    if isinstance(value, bool) or not isinstance(value, int) or value < 0:
        raise TypeError(f"Pantheon: {name} must be a non-negative integer")
    return value


def check_timeout(value: object) -> float | None:
    """Seconds per attempt; None (or 0) is no timeout."""
    if value is None:
        return None
    if isinstance(value, bool) or not isinstance(value, (int, float)) or not math.isfinite(value) or value < 0:
        raise TypeError("Pantheon: timeout must be None or a non-negative number of seconds")
    return float(value) or None


def header_safe(value: object, name: str) -> str:
    if not isinstance(value, str) or not _HEADER_SAFE.fullmatch(value):
        raise TypeError(f"Pantheon: {name} must be a non-empty string without spaces or control characters")
    return value


def read_credential(api_key: object, access_token: object) -> str:
    """Exactly one of a developer key (``pk_live_…``) or a person's OAuth access token."""
    if api_key is not None and access_token is not None:
        raise TypeError("Pantheon: pass api_key or access_token, not both")
    if access_token is not None:
        return header_safe(access_token, "access_token")
    return header_safe(api_key, "api_key (or access_token)")


def _http_url(raw: object) -> bool:
    """An absolute http(s) URL that ``urlsplit`` and httpx both read."""
    if not isinstance(raw, str):
        return False
    try:
        parts = urlsplit(raw)
        httpx.URL(raw)
    except (ValueError, httpx.InvalidURL):
        return False
    return parts.scheme in ("http", "https") and bool(parts.hostname)


def normalize_base_url(raw: object) -> str:
    """An absolute http(s) URL without its trailing slashes."""
    if not isinstance(raw, str) or not _http_url(raw):
        raise TypeError("Pantheon: base_url must be an absolute http or https URL")
    # urlsplit drops an empty "?" or "#", which would still turn every route into a query or a fragment of "/".
    if "?" in raw or "#" in raw:
        raise TypeError("Pantheon: base_url must not carry a query or a fragment")
    # httpx sends a login in the URL as Basic auth, in place of the credential.
    if "@" in urlsplit(raw).netloc:
        raise TypeError("Pantheon: base_url must not carry a user name or password")
    return raw.rstrip("/")


def check_options(options: Mapping[str, object]) -> dict[str, object]:
    unknown = sorted(set(options) - OPTION_NAMES)
    if unknown:
        raise TypeError(f"Pantheon: unknown option {unknown[0]!r}")
    return dict(options)


def split_params(params: Mapping[str, object]) -> tuple[dict[str, object], dict[str, object]]:
    """(query, options) from a method's keywords; ``from_`` is the query parameter ``from``."""
    query = {(k[:-1] if k.endswith("_") and keyword.iskeyword(k[:-1]) else k): v for k, v in params.items() if k not in OPTION_NAMES}
    return query, {k: v for k, v in params.items() if k in OPTION_NAMES}


# ─── requests ─────────────────────────────────────────────────────────────────


def _path_value(name: str, value: object) -> str:
    if isinstance(value, int) and not isinstance(value, bool):
        return str(value)
    if not isinstance(value, str) or not value:
        raise TypeError(f'Pantheon: path parameter "{name}" must be a non-empty string')
    # A dot segment would be resolved away and reach a different route.
    if value in (".", ".."):
        raise TypeError(f'Pantheon: path parameter "{name}" cannot be "{value}"')
    return quote(value, safe="")


def _query_value(name: str, value: object) -> str:
    if isinstance(value, bool):
        return "true" if value else "false"
    if isinstance(value, str) or (isinstance(value, (int, float)) and math.isfinite(value)):
        return str(value)
    raise TypeError(f'Pantheon: query parameter "{name}" must be a string, a finite number or a boolean')


def build_url(base_url: str, spec: OperationSpec, path: Mapping[str, object], query: Mapping[str, object]) -> str:
    """The full URL for one operation: path parameters encoded, query parameters in table order."""
    for key in path:
        if key not in spec.path_params:
            raise TypeError(f'Pantheon: {spec.method} {spec.path} has no path parameter "{key}"')
    for key in query:
        if key not in spec.query_params:
            raise TypeError(f'Pantheon: {spec.method} {spec.path} has no query parameter "{key}"')
    resolved = spec.path
    for name in spec.path_params:
        resolved = resolved.replace(f"{{{name}}}", _path_value(name, path.get(name)))
    pairs = [(name, _query_value(name, query[name])) for name in spec.query_params if query.get(name) is not None]
    return f"{base_url}{resolved}{'?' + urlencode(pairs) if pairs else ''}"


def idempotency_key(spec: OperationSpec, body: object, given: object) -> str | None:
    if given is not None:
        if spec.idempotency_key == "none":
            raise TypeError(f"Pantheon: {spec.method} {spec.path} takes no Idempotency-Key")
        header_safe(given, "idempotency_key")
    if spec.idempotency_key == "none":
        return None
    # A send names its key in the body too; the API refuses two that differ, so the header follows the body.
    name = spec.body_idempotency_key
    named = body.get(name) if name and isinstance(body, dict) else None
    if isinstance(named, str) and named:
        if given is not None and given != named:
            raise TypeError(f"Pantheon: idempotency_key and body.{name} differ")
        return header_safe(named, f"body.{name}")
    return given if isinstance(given, str) else str(uuid.uuid4())


def _request(method: str, url: str, headers: dict[str, str], content: bytes | None, timeout: float | None) -> httpx.Request:
    return httpx.Request(method, url, headers=headers, content=content, extensions={"timeout": httpx.Timeout(timeout).as_dict()})


def send_failed(exc: httpx.RequestError) -> PantheonError:
    """What a send that got no answer becomes."""
    if isinstance(exc, httpx.TimeoutException):
        err: PantheonError = PantheonTimeoutError(f"{API} did not answer in time", status=None, code="timeout")
    else:
        err = PantheonConnectionError(f"Could not reach the {API}", status=None, code="connection_error")
    err.__cause__ = exc
    return err


# ─── retries ──────────────────────────────────────────────────────────────────


def is_retryable_status(status: int, code: str | None = None) -> bool:
    """A rate limit, the server-side failures (501 means it never will work), and a 409
    ``idempotency_in_flight``: the first try under this key is still running."""
    if status == 429:
        return code is None or code not in _NOT_RETRIED_429_CODES
    if status == 409:
        return code == "idempotency_in_flight"
    return status >= 500 and status != 501


def is_retryable_request(method: str, key: str | None) -> bool:
    """POST and PATCH may be sent twice only with an Idempotency-Key, which makes the API replay the first answer."""
    return method in ("GET", "HEAD", "PUT", "DELETE", "OPTIONS") or key is not None


def retry_delay(retry: int, retry_after: float | None, rand: Callable[[], float] = random.random) -> float | None:
    """The wait before retry number ``retry`` (0 for the first), in seconds. The API's own hint wins;
    without one it is exponential backoff with jitter (50–100% of the step). None: the hint is too long."""
    if retry_after is not None:
        return None if retry_after > RETRY_MAX_WAIT else float(retry_after)
    step = min(RETRY_MAX_DELAY, RETRY_BASE_DELAY * 2**retry)
    return round(step * (0.5 + rand() / 2), 3)


def _retryable_error(err: PantheonError) -> bool:
    if isinstance(err, (PantheonConnectionError, PantheonTimeoutError)):
        return True
    return err.status is not None and is_retryable_status(err.status, err.code)


# ─── answers ──────────────────────────────────────────────────────────────────


def _answered(answer: object) -> httpx.Response:
    if isinstance(answer, PantheonError):
        raise answer
    return cast(httpx.Response, answer)


def _refuse_redirect(response: httpx.Response, who: str, credential: str) -> None:
    """Nothing here follows a redirect: the credential would go to wherever it points."""
    if 300 <= response.status_code < 400:
        raise PantheonError(
            f"{who} answered a redirect, which the client does not follow with {credential}",
            status=response.status_code, code="unexpected_redirect", request_id=response.headers.get(REQUEST_ID_HEADER),
        )


def _refusal(response: httpx.Response) -> PantheonError:
    return error_from_response(response.status_code, response.reason_phrase, response.headers, response.text)


def _read_json(response: httpx.Response) -> object:
    _refuse_redirect(response, API, "its credential")
    if not response.is_success:
        raise _refusal(response)
    if response.status_code == 204:
        return None
    try:
        return json.loads(response.text)
    except ValueError as cause:
        raise PantheonError(
            f"Pantheon API answered {response.status_code} with a body that is not JSON",
            status=response.status_code, code="invalid_response", request_id=response.headers.get(REQUEST_ID_HEADER),
            body=response.text[:2000],
        ) from cause


def _read_redirect(response: httpx.Response) -> str:
    """A redirect operation answers its Location; the signed link is never followed with the credential."""
    status = response.status_code
    location = response.headers.get("location")
    if 300 <= status < 400 and location:
        return str(response.request.url.join(location))
    if not 300 <= status < 400 and not response.is_success:
        raise _refusal(response)
    raise PantheonError(
        f"Pantheon API answered {status} without the redirect it documents",
        status=status, code="invalid_response", request_id=response.headers.get(REQUEST_ID_HEADER), body=response.text[:2000],
    )


# ─── calls ────────────────────────────────────────────────────────────────────


def call(
    cfg: Config,
    name: str,
    path: Mapping[str, object] | None = None,
    query: Mapping[str, object] | None = None,
    body: object = None,
    options: Mapping[str, object] | None = None,
) -> Steps[object]:
    """Any operation by its generated name, with its retries."""
    spec = OPERATIONS.get(name)
    if spec is None:
        raise TypeError(f'Pantheon: unknown operation "{name}"')
    options = options or {}
    url = build_url(cfg.base_url, spec, path or {}, query or {})
    if spec.body == "none" and body is not None:
        raise TypeError(f"Pantheon: {spec.method} {spec.path} takes no body")
    if spec.body == "required" and body is None:
        raise TypeError(f"Pantheon: {spec.method} {spec.path} needs a body")
    key = idempotency_key(spec, body, options.get("idempotency_key"))
    headers = {"Accept": "application/json", "Authorization": f"Bearer {cfg.token}", "User-Agent": USER_AGENT}
    if body is not None:
        headers["Content-Type"] = "application/json"
    if key is not None:
        headers["Idempotency-Key"] = key
    try:
        content = None if body is None else json.dumps(body, separators=(",", ":"), ensure_ascii=False, allow_nan=False).encode()
    except ValueError as cause:
        raise TypeError(f"Pantheon: the body of {spec.method} {spec.path} is not JSON (NaN and infinity have no JSON form)") from cause
    max_retries = check_count("max_retries", options.get("max_retries", cfg.max_retries))
    timeout = check_timeout(options.get("timeout", cfg.timeout))
    retryable = is_retryable_request(spec.method, key)
    retry = 0
    while True:
        answer = yield _request(spec.method, url, headers, content, timeout)
        try:
            response = _answered(answer)
            return _read_redirect(response) if spec.redirect else _read_json(response)
        except PantheonError as err:
            delay = retry_delay(retry, err.retry_after) if retryable and retry < max_retries and _retryable_error(err) else None
            if delay is None:
                raise
        yield delay
        retry += 1


def put_bytes(url: object, data: bytes, content_type: str, options: Mapping[str, object]) -> Steps[None]:
    """PUT raw bytes to a link the API handed out: no credential, no redirect followed."""
    if not isinstance(url, str) or not _http_url(url):
        raise PantheonError("The upload link the API answered is not an http(s) URL", status=None, code="invalid_response")
    # Large files take a while: only a timeout the caller asked for applies here.
    answer = yield _request("PUT", url, {"Content-Type": content_type}, data, check_timeout(options.get("timeout")))
    response = _answered(answer)
    _refuse_redirect(response, "The upload link", "the file's bytes")
    if not response.is_success:
        err = _refusal(response)
        raise PantheonError(
            f"The upload of the file's bytes was refused ({response.status_code})",
            status=response.status_code, code="upload_refused", request_id=err.request_id, body=err.body,
        )


def upload_file(cfg: Config, data: object, filename: object, content_type: object, options: Mapping[str, object]) -> Steps[object]:
    """Start → PUT the bytes to the one-time link (no credential) → finish. Answers the stored file."""
    if not isinstance(data, (bytes, bytearray, memoryview)):
        raise TypeError("Pantheon: upload_file data must be bytes, a bytearray or a memoryview")
    if not isinstance(content_type, str) or not content_type:
        raise TypeError("Pantheon: upload_file needs a content_type")
    if not isinstance(filename, str) or not filename:
        raise TypeError("Pantheon: upload_file needs a filename")
    content = bytes(data)
    body = {"filename": filename, "content_type": content_type, "size": len(content)}
    started = yield from call(cfg, "post_uploads", body=body, options=options)
    upload = started.get("upload") if isinstance(started, dict) else None
    upload_id = upload.get("id") if isinstance(upload, dict) else None
    put_url = upload.get("put_url") if isinstance(upload, dict) else None
    if not (isinstance(upload_id, str) and upload_id and isinstance(put_url, str) and put_url):
        raise PantheonError(
            "POST /v1/uploads answered without upload.id and upload.put_url", status=None, code="invalid_response", body=started
        )
    yield from put_bytes(put_url, content, content_type, options)
    return (yield from call(cfg, "post_uploads_by_id_finish", path={"id": upload_id}, options=options))


def bulk_import(
    cfg: Config,
    object: str,
    body: Mapping[str, object],
    stage: Mapping[str, object] | None,
    confirm: Callable[[object], object] | None,
    options: Mapping[str, object],
) -> Steps[dict[str, object]]:
    """Preview, then (unless ``confirm`` answers False) upsert the rows, or stage them for review.
    One Idempotency-Key covers the write and its retries; pass your own to make a rerun replay."""
    path = {"object": object}
    read_options = {k: v for k, v in options.items() if k != "idempotency_key"}
    preview = yield from call(cfg, "post_records_by_object_bulk_upsert_preview", path=path, body=body, options=read_options)
    if confirm is not None:
        verdict = confirm(preview)
        if inspect.isawaitable(verdict):
            verdict = yield verdict
        if verdict is False:
            return {"preview": preview, "upserted": None, "staged": None}
    if stage is not None:
        rows = {k: body[k] for k in ("records", "match_on", "mode") if k in body}
        staged = yield from call(cfg, "post_records_by_object_bulk_upsert_stage", path=path, body={**stage, **rows}, options=options)
        return {"preview": preview, "upserted": None, "staged": staged}
    upserted = yield from call(cfg, "post_records_by_object_bulk_upsert", path=path, body=body, options=options)
    return {"preview": preview, "upserted": upserted, "staged": None}


# ─── pages ────────────────────────────────────────────────────────────────────


def page_items(page: object, items: Callable[[object], object]) -> list[object]:
    """A page's items. A page without its list is an unreadable answer, never an empty page."""
    found = items(page)
    if not isinstance(found, list):
        raise PantheonError("A list page came back without its items", status=None, code="invalid_response", body=page)
    return found


def next_cursor(page: object, seen: set[str]) -> str | None:
    """The cursor for the next page; None once a page has none (or says ``has_more: false``). A repeat raises."""
    cursor = page.get("next_cursor") if isinstance(page, dict) else None
    if not isinstance(cursor, str) or not cursor or (isinstance(page, dict) and page.get("has_more") is False):
        return None
    if cursor in seen:
        raise PantheonError("The API answered the same cursor twice", status=None, code="pagination_loop", body=page)
    seen.add(cursor)
    return cursor
