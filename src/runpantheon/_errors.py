"""The one error type the SDK raises for a failed call, read from the API's real error bodies.

The API answers four shapes:

- ``{"error": {"code", "message", "details"?}}``: the API's own envelope
- ``{"error": {"code", "message", "retryAfterMs", "scope"}, "retry_after_seconds"}``: a rate limit
- ``{"status": "error", "type", "message", "retryAfterMs"}``: an older rate-limit shape
- ``{"statusCode", "code"?, "error", "message"}``: a request refused before it was read

Anything else (an HTML page from a proxy, an empty body) still becomes a
PantheonError with the status and the start of the raw text.
"""

from __future__ import annotations

import json
import math
import re
import time
from collections.abc import Mapping
from datetime import timezone
from email.utils import parsedate_to_datetime

REQUEST_ID_HEADER = "x-request-id"
RAW_BODY_MAX_CHARS = 2000
"""How much of a body that is not JSON an error keeps."""


class PantheonError(Exception):
    """A failed call. ``status`` is None when no answer arrived (a network failure or a timeout), never 0."""

    def __init__(
        self,
        message: str,
        *,
        status: int | None,
        code: str,
        details: dict[str, object] | None = None,
        request_id: str | None = None,
        retry_after: float | None = None,
        body: object = None,
    ) -> None:
        super().__init__(message)
        self.message = message
        self.status = status
        self.code = code
        """The machine-readable code, e.g. ``invalid_values`` or ``rate_limited``."""
        self.details = details
        self.request_id = request_id
        """The ``X-Request-ID`` the API answered with: quote it to support."""
        self.retry_after = retry_after
        """The wait the API asked for, from ``Retry-After`` or the body, in seconds."""
        self.body = body
        """The parsed error body, or the start of its text when it was not JSON."""

    def __reduce__(self) -> tuple[object, ...]:
        # Exception's own reduce calls cls(message), which the keyword-only fields refuse; copy, deepcopy and
        # pickle (concurrent.futures, multiprocessing, task queues) rebuild it from its fields instead.
        return (_rebuild, (type(self), self.args, dict(vars(self))))


def _rebuild(cls: type[PantheonError], args: tuple[object, ...], fields: dict[str, object]) -> PantheonError:
    err = cls.__new__(cls)
    Exception.__init__(err, *args)
    vars(err).update(fields)
    return err


class PantheonConnectionError(PantheonError):
    """No answer arrived: DNS, a refused connection, a reset."""


class PantheonTimeoutError(PantheonError):
    """No answer arrived within the call's timeout."""


class InsufficientScopeError(PantheonError):
    """A 403 whose ``WWW-Authenticate`` says the OAuth token lacks a scope; never retried."""

    def __init__(
        self,
        message: str,
        *,
        scope: str | None,
        resource_metadata: str | None,
        status: int | None,
        code: str,
        details: dict[str, object] | None = None,
        request_id: str | None = None,
        retry_after: float | None = None,
        body: object = None,
    ) -> None:
        super().__init__(
            message, status=status, code=code, details=details, request_id=request_id, retry_after=retry_after, body=body
        )
        self.scope = scope
        """The scopes the challenge names, space-separated; None when it names none."""
        self.resource_metadata = resource_metadata
        """The URL of the resource's OAuth metadata document (RFC 9728); None when the challenge gives none."""


def _str(value: object) -> str | None:
    return value if isinstance(value, str) and value else None


def _non_negative(value: object) -> float | None:
    if isinstance(value, bool) or not isinstance(value, (int, float)) or not math.isfinite(value) or value < 0:
        return None
    return float(value)


def parse_retry_after(value: str | None, now: float | None = None) -> float | None:
    """``Retry-After`` in seconds: delta-seconds or an HTTP date. Anything else is no hint (None), never a guess."""
    if value is None:
        return None
    text = value.strip()
    if re.fullmatch(r"[0-9]+(\.[0-9]+)?", text):
        return float(text)
    if not re.search(r"[a-z]", text, re.I):
        return None
    try:
        when = parsedate_to_datetime(text)
    except (TypeError, ValueError):
        return None
    # An HTTP date is always GMT: asctime() carries no zone and "-0000" parses without one, never local time.
    at = (when if when.tzinfo else when.replace(tzinfo=timezone.utc)).timestamp()
    return max(0.0, at - (time.time() if now is None else now))


_CHALLENGE_PART = re.compile(
    r"""([!#$%&'*+.^_`|~\w-]+)(?:\s*=\s*(?:"((?:[^"\\]|\\.)*)"|([!#$%&'*+.^_`|~\w-]+)))?""", re.ASCII
)


def parse_bearer_challenge(header: str | None) -> dict[str, str] | None:
    """The parameters of the first Bearer challenge in a ``WWW-Authenticate`` value (RFC 9110 §11.6.1); None without one."""
    if header is None:
        return None
    params: dict[str, str] | None = None
    at = 0
    while at < len(header):
        part = _CHALLENGE_PART.match(header, at)
        if not part:
            at += 1
            continue
        at = part.end()
        name, quoted, plain = part.groups()
        value = plain if quoted is None else re.sub(r"\\(.)", r"\1", quoted)
        if value is None:
            if params is not None:
                return params
            if name.lower() == "bearer":
                params = {}
        elif params is not None and name.lower() not in params:
            params[name.lower()] = value
    return params


def _read_envelope(body: object) -> tuple[str | None, str | None, dict[str, object] | None, float | None] | None:
    """(code, message, details, retry_after in seconds) from a known error shape."""
    if not isinstance(body, dict):
        return None
    error = body.get("error")
    if isinstance(error, dict):
        details: dict[str, object] | None = error["details"] if isinstance(error.get("details"), dict) else None
        scope = _str(error.get("scope"))
        if details is None and scope:
            details = {"scope": scope}
        ms = _non_negative(error.get("retryAfterMs"))
        seconds = _non_negative(body.get("retry_after_seconds"))
        # A send's 409 idempotency_in_flight names its wait in details.
        in_flight = _non_negative(details.get("retry_after_ms")) if details else None
        wait = ms / 1000 if ms is not None else seconds if seconds is not None else in_flight / 1000 if in_flight is not None else None
        return _str(error.get("code")), _str(error.get("message")), details, wait
    if body.get("status") == "error" and _str(body.get("type")):
        ms = _non_negative(body.get("retryAfterMs"))
        return _str(body.get("type")), _str(body.get("message")), None, None if ms is None else ms / 1000
    if isinstance(body.get("statusCode"), int) and (_str(body.get("message")) or _str(body.get("code"))):
        return _str(body.get("code")), _str(body.get("message")), None, None
    return None


def error_from_response(
    status: int, reason: str, headers: Mapping[str, str], text: str, now: float | None = None
) -> PantheonError:
    """The error for an answer that is not a success. ``headers`` reads case-insensitively (an httpx Headers)."""
    header_wait = parse_retry_after(headers.get("retry-after"), now)
    parsed: object = None
    is_json = False
    if text.strip():
        try:
            parsed, is_json = json.loads(text), True
        except ValueError:
            pass
    code, message, details, body_wait = _read_envelope(parsed) or (None, None, None, None)
    request_id = headers.get(REQUEST_ID_HEADER)
    retry_after = header_wait if header_wait is not None else body_wait
    raw = parsed if is_json else text[:RAW_BODY_MAX_CHARS]
    message = message or f"Pantheon API answered {status}{f' {reason}' if reason else ''}"
    challenge = parse_bearer_challenge(headers.get("www-authenticate")) if status == 403 else None
    if not challenge or challenge.get("error") != "insufficient_scope":
        return PantheonError(
            message, status=status, code=code or f"http_{status}", details=details, request_id=request_id,
            retry_after=retry_after, body=raw,
        )
    return InsufficientScopeError(
        message, status=status, code=code or "insufficient_scope", details=details, request_id=request_id,
        retry_after=retry_after, body=raw, scope=challenge.get("scope") or None,
        resource_metadata=challenge.get("resource_metadata") or None,
    )
