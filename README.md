# Pantheon SDK for Python

The official Python client for the [Pantheon](https://pantheon.run) API. Read and update your contacts, chats, notes, meetings and CRM records, and send messages, from your own code.

- **Typed:** every request body and every answer has its `TypedDict` in `runpantheon.types`.
- **Safe to retry:** failed calls are retried for you, and a retried send never goes out twice.
- **Sync and async:** `Pantheon` and `AsyncPantheon` make the same calls; the one dependency is `httpx`.

**Docs:** [docs.pantheon.run/python-sdk](https://docs.pantheon.run/python-sdk) &nbsp;·&nbsp; **PyPI:** [runpantheon](https://pypi.org/project/runpantheon) &nbsp;·&nbsp; **Source:** [runpantheon/sdk-python](https://github.com/runpantheon/sdk-python)

## Install

```sh
pip install runpantheon
```

It needs Python 3.11 or newer.

## Quickstart

Create a developer key in Pantheon under **Settings → Developer**, then:

```python
import os
from runpantheon import Pantheon

pantheon = Pantheon(api_key=os.environ["PANTHEON_API_KEY"])  # pk_live_…
page = pantheon.records.list("contacts", limit=25)
pantheon.messages.send({"contact_id": page["data"][0]["id"], "text": "Hello from the SDK"})
```

With asyncio, use `AsyncPantheon` and `await` each call.

## What you can do

| Area | Calls |
|---|---|
| Contacts, companies, deals | `records.list`, `get`, `create`, `update`, `delete`, `restore`, `bulk_import` |
| Chats and messages | `chats.list`, `chats.search`, `chats.messages`, `messages.send` |
| Email | `email.send`, `email.threads`, `email.thread` |
| Notes and meetings | `notes.list`, `notes.get`, `meetings.list`, `meetings.search`, `meetings.get` |
| Files | `files.search`, `uploads.upload_file` |
| Share links | `shares.create`, `list`, `get`, `update`, `revoke`, `views` |
| AI and usage | `ai.query`, `usage.get` |

Keyword arguments are the call's query parameters (`from_` for `from`). Lists come back a page at a time; `pantheon.paginate(...)` walks every page for you. Any operation is also `pantheon.request(name, path=..., query=..., body=...)`, by its name in `runpantheon.OPERATIONS`.

## When something goes wrong

Every failed call raises a `PantheonError` with the HTTP `status`, a `code` and a readable `message`; `status` is `None` when no answer arrived (`PantheonConnectionError`, `PantheonTimeoutError`). Retries, timeouts and every error type are described in the [documentation](https://docs.pantheon.run/python-sdk).

The SDK is new, so some method names may still change.

## Questions and bugs

Open an issue on [runpantheon/sdk-python](https://github.com/runpantheon/sdk-python/issues), or ask in [Pantheon's discussions](https://github.com/runpantheon/pantheon/discussions).

## License

MIT. Owned by Pantheon Labs.
