"""The two clients: Pantheon (sync) and AsyncPantheon (async). Each only runs the steps _core yields."""

from __future__ import annotations

import asyncio
import inspect
import time
from collections.abc import AsyncIterator, Awaitable, Callable, Iterator, Mapping
from types import TracebackType
from typing import Any

import httpx

from . import _core
from ._generated.operations import OperationName
from ._resources import Ai, Chats, Contacts, Deals, Email, Files, Meetings, Messages, Notes, Records, Shares, Uploads, Usage


def _check_http(http_client: object, transport: object, client_type: type, transport_type: type) -> None:
    """The other runner's client would send the request and fail reading its answer, so a send could go out unseen."""
    if http_client is not None and transport is not None:
        raise TypeError("Pantheon: pass http_client or transport, not both")
    if http_client is not None and not isinstance(http_client, client_type):
        raise TypeError(f"Pantheon: http_client must be an httpx.{client_type.__name__}")
    if transport is not None and not isinstance(transport, transport_type):
        raise TypeError(f"Pantheon: transport must be an httpx.{transport_type.__name__}")


class BaseClient:
    def __init__(
        self, api_key: str | None, access_token: str | None, base_url: str, timeout: float | None, max_retries: int
    ) -> None:
        self._cfg = _core.Config(
            base_url=_core.normalize_base_url(base_url),
            token=_core.read_credential(api_key, access_token),
            timeout=_core.check_timeout(timeout),
            max_retries=_core.check_count("max_retries", max_retries),
        )
        self.ai = Ai(self)
        self.chats = Chats(self)
        self.contacts = Contacts(self)
        self.deals = Deals(self)
        self.email = Email(self)
        self.files = Files(self)
        self.meetings = Meetings(self)
        self.messages = Messages(self)
        self.notes = Notes(self)
        self.records = Records(self)
        self.shares = Shares(self)
        self.uploads = Uploads(self)
        self.usage = Usage(self)

    def _run(self, steps: _core.Steps[Any]) -> Any:
        raise NotImplementedError

    def _call(self, name: str, path: Mapping[str, object] | None, body: object, params: Mapping[str, object]) -> Any:
        query, options = _core.split_params(params)
        return self._run(_core.call(self._cfg, name, path, query, body, options))

    def request(
        self,
        name: OperationName,
        *,
        path: Mapping[str, object] | None = None,
        query: Mapping[str, object] | None = None,
        body: object = None,
        **options: object,
    ) -> Any:
        """Any operation by its generated name (``runpantheon.OPERATIONS``); the namespaces are thin calls into this."""
        return self._run(_core.call(self._cfg, name, path, query, body, _core.check_options(options)))


class Pantheon(BaseClient):
    """The Pantheon API client. Pass exactly one credential: ``api_key`` (``pk_live_…``) or ``access_token``."""

    def __init__(
        self,
        api_key: str | None = None,
        *,
        access_token: str | None = None,
        base_url: str = _core.DEFAULT_BASE_URL,
        timeout: float | None = _core.DEFAULT_TIMEOUT,
        max_retries: int = _core.DEFAULT_MAX_RETRIES,
        http_client: httpx.Client | None = None,
        transport: httpx.BaseTransport | None = None,
    ) -> None:
        super().__init__(api_key, access_token, base_url, timeout, max_retries)
        _check_http(http_client, transport, httpx.Client, httpx.BaseTransport)
        self._owns_http = http_client is None
        self._http = http_client or httpx.Client(transport=transport)
        self._sleep: Callable[[float], object] = time.sleep

    def _run(self, steps: _core.Steps[Any]) -> Any:
        try:
            step = next(steps)
            while True:
                if isinstance(step, httpx.Request):
                    try:
                        answer: object = self._http.send(step, auth=None, follow_redirects=False)
                    except httpx.RequestError as exc:
                        answer = _core.send_failed(exc)
                    step = steps.send(answer)
                elif isinstance(step, (int, float)):
                    self._sleep(step)
                    step = steps.send(None)
                else:
                    if inspect.iscoroutine(step):
                        step.close()
                    raise TypeError("Pantheon: a callback answered an awaitable; use AsyncPantheon")
        except StopIteration as done:
            return done.value

    def paginate(self, fetch_page: Callable[[str | None], Any], items: Callable[[Any], Any]) -> Iterator[Any]:
        """Every item of a cursor-paged list, page after page, until a page has no ``next_cursor``::

            for record in pantheon.paginate(
                lambda cursor: pantheon.records.list("contacts", cursor=cursor, limit=100),
                lambda page: page["data"],
            ): ...
        """
        seen: set[str] = set()
        cursor: str | None = None
        while True:
            page = fetch_page(cursor)
            yield from _core.page_items(page, items)
            cursor = _core.next_cursor(page, seen)
            if cursor is None:
                return

    def close(self) -> None:
        """Closes the connection pool, unless it is an ``http_client`` you passed."""
        if self._owns_http:
            self._http.close()

    def __enter__(self) -> Pantheon:
        return self

    def __exit__(self, *exc: type[BaseException] | BaseException | TracebackType | None) -> None:
        self.close()


class AsyncPantheon(BaseClient):
    """The Pantheon API client for asyncio: the same calls as Pantheon, each awaited."""

    def __init__(
        self,
        api_key: str | None = None,
        *,
        access_token: str | None = None,
        base_url: str = _core.DEFAULT_BASE_URL,
        timeout: float | None = _core.DEFAULT_TIMEOUT,
        max_retries: int = _core.DEFAULT_MAX_RETRIES,
        http_client: httpx.AsyncClient | None = None,
        transport: httpx.AsyncBaseTransport | None = None,
    ) -> None:
        super().__init__(api_key, access_token, base_url, timeout, max_retries)
        _check_http(http_client, transport, httpx.AsyncClient, httpx.AsyncBaseTransport)
        self._owns_http = http_client is None
        self._http = http_client or httpx.AsyncClient(transport=transport)
        self._sleep: Callable[[float], Awaitable[object]] = asyncio.sleep

    async def _run(self, steps: _core.Steps[Any]) -> Any:
        try:
            step = next(steps)
            while True:
                if isinstance(step, httpx.Request):
                    try:
                        answer: object = await self._http.send(step, auth=None, follow_redirects=False)
                    except httpx.RequestError as exc:
                        answer = _core.send_failed(exc)
                    step = steps.send(answer)
                elif isinstance(step, (int, float)):
                    await self._sleep(step)
                    step = steps.send(None)
                else:
                    step = steps.send(await step)
        except StopIteration as done:
            return done.value

    async def paginate(
        self, fetch_page: Callable[[str | None], Awaitable[Any]], items: Callable[[Any], Any]
    ) -> AsyncIterator[Any]:
        """Every item of a cursor-paged list: ``async for record in pantheon.paginate(...)``, as on Pantheon."""
        seen: set[str] = set()
        cursor: str | None = None
        while True:
            page = await fetch_page(cursor)
            for item in _core.page_items(page, items):
                yield item
            cursor = _core.next_cursor(page, seen)
            if cursor is None:
                return

    async def aclose(self) -> None:
        """Closes the connection pool, unless it is an ``http_client`` you passed."""
        if self._owns_http:
            await self._http.aclose()

    async def __aenter__(self) -> AsyncPantheon:
        return self

    async def __aexit__(self, *exc: type[BaseException] | BaseException | TracebackType | None) -> None:
        await self.aclose()
