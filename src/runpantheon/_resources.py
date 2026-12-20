"""The namespaces: each method is one call into the generated operations table, named the way a developer
would guess. Paths, methods and parameter placement come from the table, never from here.

Keyword arguments are the operation's query parameters (``from_`` for ``from``), plus ``idempotency_key``,
``timeout`` and ``max_retries`` for the call itself. One set of namespaces serves both clients: on
AsyncPantheon every method answers an awaitable.

Two helpers run more than one call: ``uploads.upload_file`` (start → PUT the bytes → finish) and
``records.bulk_import`` (preview → confirm → upsert or stage).
"""

from __future__ import annotations

from collections.abc import Callable, Mapping
from typing import TYPE_CHECKING, Any

from . import _core
from ._generated import types as t

if TYPE_CHECKING:
    from ._client import BaseClient


class _Namespace:
    def __init__(self, client: BaseClient) -> None:
        self._c = client


class Records(_Namespace):
    def list(self, object: str, **params: object) -> Any:
        return self._c._call("get_records_by_object", {"object": object}, None, params)

    def get(self, object: str, id: str, **params: object) -> Any:
        return self._c._call("get_records_by_object_by_id", {"object": object, "id": id}, None, params)

    def create(self, object: str, body: t.PostRecordsByObjectBody, **params: object) -> Any:
        return self._c._call("post_records_by_object", {"object": object}, body, params)

    def update(self, object: str, id: str, body: t.PatchRecordsByObjectByIdBody, **params: object) -> Any:
        return self._c._call("patch_records_by_object_by_id", {"object": object, "id": id}, body, params)

    def delete(self, object: str, id: str, **params: object) -> Any:
        """A soft delete: ``restore`` brings it back."""
        return self._c._call("delete_records_by_object_by_id", {"object": object, "id": id}, None, params)

    def restore(self, object: str, id: str, **params: object) -> Any:
        return self._c._call("post_records_by_object_by_id_restore", {"object": object, "id": id}, None, params)

    def fields(self, object: str, **params: object) -> Any:
        """The table's fields, sort keys and match keys."""
        return self._c._call("get_records_by_object_fields", {"object": object}, None, params)

    def backlinks(self, object: str, id: str, **params: object) -> Any:
        return self._c._call("get_records_by_object_by_id_backlinks", {"object": object, "id": id}, None, params)

    def preview_bulk_upsert(self, object: str, body: t.PostRecordsByObjectBulkUpsertPreviewBody, **params: object) -> Any:
        """The plan ``bulk_upsert`` would run; writes nothing."""
        return self._c._call("post_records_by_object_bulk_upsert_preview", {"object": object}, body, params)

    def bulk_upsert(self, object: str, body: t.PostRecordsByObjectBulkUpsertBody, **params: object) -> Any:
        return self._c._call("post_records_by_object_bulk_upsert", {"object": object}, body, params)

    def bulk_change(self, object: str, body: t.PostRecordsByObjectBulkBody, **params: object) -> Any:
        """One change (``set``, or ``action: "soft_delete"``) to every record ``filter`` matches. A dry run
        (``matched``, ``sample``) unless ``dry_run`` is False, which queues a job (``job_id``); ``bulk_status`` reads it."""
        return self._c._call("post_records_by_object_bulk", {"object": object}, body, params)

    def bulk_status(self, object: str, job_id: str, **params: object) -> Any:
        return self._c._call("get_records_by_object_bulk_by_job_id", {"object": object, "job_id": job_id}, None, params)

    def stage_bulk_upsert(self, object: str, body: t.PostRecordsByObjectBulkUpsertStageBody, **params: object) -> Any:
        """Stages the rows for review in Actions instead of writing them."""
        return self._c._call("post_records_by_object_bulk_upsert_stage", {"object": object}, body, params)

    def bulk_import(
        self,
        object: str,
        body: t.PostRecordsByObjectBulkUpsertBody,
        *,
        stage: Mapping[str, object] | None = None,
        confirm: Callable[[Any], object] | None = None,
        **options: object,
    ) -> Any:
        """Preview, then (unless ``confirm(preview)`` answers False) upsert the rows, or stage them for review when
        ``stage`` (the stage body without the rows) is given. Answers ``{"preview", "upserted", "staged"}``. One
        Idempotency-Key covers the write and its retries; pass your own to make a rerun of the whole import replay."""
        steps = _core.bulk_import(self._c._cfg, object, body, stage, confirm, _core.check_options(options))
        return self._c._run(steps)


class Uploads(_Namespace):
    def create(self, body: t.PostUploadsBody, **params: object) -> Any:
        """Starts an upload: answers the one-time ``put_url``. ``upload_file`` runs all three steps."""
        return self._c._call("post_uploads", None, body, params)

    def finish(self, id: str, **params: object) -> Any:
        return self._c._call("post_uploads_by_id_finish", {"id": id}, None, params)

    def upload_file(
        self, data: bytes | bytearray | memoryview, *, filename: str, content_type: str, **options: object
    ) -> Any:
        """Start → PUT the bytes to the one-time link (no API key) → finish. Answers the stored file."""
        return self._c._run(_core.upload_file(self._c._cfg, data, filename, content_type, _core.check_options(options)))


class Ai(_Namespace):
    def query(self, body: t.PostAiQueryBody, **params: object) -> Any:
        return self._c._call("post_ai_query", None, body, params)


class Chats(_Namespace):
    def list(self, **params: object) -> Any:
        return self._c._call("get_chats", None, None, params)

    def search(self, **params: object) -> Any:
        return self._c._call("get_chats_search", None, None, params)

    def messages(self, contact_id: str, **params: object) -> Any:
        """One chat's messages, by the contact's id."""
        return self._c._call("get_chats_by_contact_id_messages", {"contactId": contact_id}, None, params)


class ContactNotes(_Namespace):
    def list(self, contact_id: str, **params: object) -> Any:
        return self._c._call("get_contacts_by_id_notes", {"id": contact_id}, None, params)

    def create(self, contact_id: str, body: t.PostContactsByIdNotesBody, **params: object) -> Any:
        return self._c._call("post_contacts_by_id_notes", {"id": contact_id}, body, params)


class Contacts(_Namespace):
    def __init__(self, client: BaseClient) -> None:
        super().__init__(client)
        self.notes = ContactNotes(client)


class DealParties(_Namespace):
    """The people and companies linked to a deal."""

    def list(self, deal_id: str, **params: object) -> Any:
        return self._c._call("get_deals_by_id_contacts", {"id": deal_id}, None, params)

    def link(self, deal_id: str, body: t.PostDealsByIdContactsBody, **params: object) -> Any:
        return self._c._call("post_deals_by_id_contacts", {"id": deal_id}, body, params)

    def remove(self, deal_id: str, party_id: str, **params: object) -> Any:
        return self._c._call("delete_deals_by_id_contacts_by_party_id", {"id": deal_id, "party_id": party_id}, None, params)


class Deals(_Namespace):
    def __init__(self, client: BaseClient) -> None:
        super().__init__(client)
        self.parties = DealParties(client)


class Email(_Namespace):
    def send(self, body: t.PostEmailSendBody, **params: object) -> Any:
        return self._c._call("post_email_send", None, body, params)

    def threads(self, **params: object) -> Any:
        """Your own synced Gmail: search with ``q``, or the newest threads."""
        return self._c._call("get_email_threads", None, None, params)

    def thread(self, thread_id: str, **params: object) -> Any:
        """One of your threads, oldest message first, each message with its attachments."""
        return self._c._call("get_email_threads_by_id", {"id": thread_id}, None, params)

    def attachment(self, message_id: str, file_id: str, **params: object) -> Any:
        """One attachment of one of your messages: a page of its text, or (``format="link"``) a signed link to the original."""
        path = {"messageId": message_id, "fileId": file_id}
        return self._c._call("get_email_messages_by_message_id_files_by_file_id", path, None, params)


class Files(_Namespace):
    def search(self, **params: object) -> Any:
        return self._c._call("get_files_search", None, None, params)

    def text(self, file_id: str, **params: object) -> Any:
        """A file's extracted text, in chunks."""
        return self._c._call("get_files_by_id_text", {"id": file_id}, None, params)

    def url(self, hash: str, **params: object) -> Any:
        """A short-lived signed link to a file's bytes (the redirect's Location, not followed)."""
        return self._c._call("get_r_by_hash", {"hash": hash}, None, params)


class Meetings(_Namespace):
    def list(self, **params: object) -> Any:
        return self._c._call("get_meetings", None, None, params)

    def search(self, **params: object) -> Any:
        return self._c._call("get_meetings_search", None, None, params)

    def get(self, id: str, **params: object) -> Any:
        return self._c._call("get_meetings_by_id", {"id": id}, None, params)


class Messages(_Namespace):
    def send(self, body: t.PostMessagesSendBody, **params: object) -> Any:
        return self._c._call("post_messages_send", None, body, params)

    def get_send(self, send_id: str, **params: object) -> Any:
        """Where a send stands (a phone or a Mac may still be sending it)."""
        return self._c._call("get_messages_sends_by_id", {"id": send_id}, None, params)


class Notes(_Namespace):
    def list(self, **params: object) -> Any:
        return self._c._call("get_notes", None, None, params)

    def get(self, id: str, **params: object) -> Any:
        return self._c._call("get_notes_by_id", {"id": id}, None, params)

    def folders(self, **params: object) -> Any:
        return self._c._call("get_notes_folders", None, None, params)


class Shares(_Namespace):
    """Your files on a link anyone can open, within the settings you give."""

    def create(self, body: t.PostSharesBody, **params: object) -> Any:
        return self._c._call("post_shares", None, body, params)

    def list(self, **params: object) -> Any:
        return self._c._call("get_shares", None, None, params)

    def get(self, id: str, **params: object) -> Any:
        return self._c._call("get_shares_by_id", {"id": id}, None, params)

    def update(self, id: str, body: t.PatchSharesByIdBody, **params: object) -> Any:
        """A setting you leave out stays as it is."""
        return self._c._call("patch_shares_by_id", {"id": id}, body, params)

    def revoke(self, id: str, **params: object) -> Any:
        """Turns the link off at once, for good."""
        return self._c._call("post_shares_by_id_revoke", {"id": id}, None, params)

    def views(self, id: str, **params: object) -> Any:
        """Who opened it, one entry per visit."""
        return self._c._call("get_shares_by_id_views", {"id": id}, None, params)


class Usage(_Namespace):
    def get(self, **params: object) -> Any:
        return self._c._call("get_usage", None, None, params)
