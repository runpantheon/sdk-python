# Generated from the Pantheon API's OpenAPI spec. Do not edit.

from __future__ import annotations

from typing import Literal, NotRequired, TypeAlias, TypedDict


class EdgeRateLimitEnvelopeError(TypedDict):
    code: Literal["rate_limited"]
    message: str
    retryAfterMs: int
    """Milliseconds to wait before retrying"""
    scope: Literal["account", "network"]


class EdgeRateLimitEnvelope(TypedDict):
    error: EdgeRateLimitEnvelopeError
    retry_after_seconds: int
    """Whole seconds to wait before retrying"""


class EdgeRateLimitError(TypedDict):
    message: str
    retryAfterMs: int
    """Milliseconds to wait before retrying"""
    status: Literal["error"]
    type: Literal["rate_limited"]


class ErrorError(TypedDict):
    code: str
    """Machine-readable error code"""
    details: NotRequired[dict[str, object] | None]
    message: str | None
    """Human-readable message"""


class Error(TypedDict):
    error: ErrorError


class RequestError(TypedDict):
    code: NotRequired[str]
    """The error code"""
    error: str
    """The HTTP reason phrase"""
    message: str
    """What is wrong with the request"""
    statusCode: int
    """The HTTP status"""


class FreshnessImessage(TypedDict):
    last_received_at: NotRequired[str | None]
    """When this account's device last delivered messages that were accepted; null when unknown."""


class FreshnessTelegram(TypedDict):
    last_synced_at: NotRequired[str | None]
    """The last time Telegram delivered for this account: the last live sync or finished import, whichever is newer. null means not measured, never "never synced"."""


class FreshnessWhatsappPersonal(TypedDict):
    last_received_at: NotRequired[str | None]
    """When this account's device last delivered messages that were accepted; null when unknown."""


class Freshness(TypedDict):
    """How fresh the result is, per channel it covers: the last upload received from this account's device (WhatsApp, iMessage), or the last Telegram sync. Not the newest message: a device that is on but quiet may have nothing to upload."""

    imessage: NotRequired[FreshnessImessage]
    telegram: NotRequired[FreshnessTelegram]
    whatsapp_personal: NotRequired[FreshnessWhatsappPersonal]


class GetRecordsByObjectByIdResponse(TypedDict):
    record: NotRequired[Record]


class GetSharesByIdResponse(TypedDict):
    share: NotRequired[Share]


class PartyCompany(TypedDict):
    accessible: NotRequired[bool | None]
    deleted: NotRequired[bool | None]
    id: NotRequired[str | None]
    name: NotRequired[str | None]


class PartyContact(TypedDict):
    accessible: NotRequired[bool | None]
    deleted: NotRequired[bool | None]
    id: NotRequired[str | None]
    name: NotRequired[str | None]


class Party(TypedDict):
    added_at: NotRequired[str | None]
    company: NotRequired[PartyCompany | None]
    contact: NotRequired[PartyContact | None]
    id: NotRequired[str]
    kind: NotRequired[Literal["contact", "company", "unlinked"]]
    label: NotRequired[str | None]
    role: NotRequired[str]
    role_label: NotRequired[str]


class PostRecordsByObjectBulkUpsertBody(TypedDict):
    match_on: NotRequired[object]
    """Array of the table's match keys, in precedence order (default: the table's own)."""
    mode: NotRequired[object]
    """upsert (default) | create_only | update_only"""
    on_match: NotRequired[object]
    """skip (default: a matched row writes nothing) | fill_empty (fills empty fields, never overwrites)"""
    records: NotRequired[object]
    """Array of 1 to 500 rows { id?, values, source? } — values as in POST /v1/records/{object}; a deal or company source is { kind, external_id, account?, ref? }, where account (the Attio workspace, HubSpot portal or Salesforce org the id lives in) is required for attio, hubspot and salesforce and refused for the other kinds."""


class PostRecordsByObjectBulkUpsertPreviewResponseResultsItemConflictsItem(TypedDict):
    current: NotRequired[object]
    field: NotRequired[str]
    incoming: NotRequired[object]


class PostRecordsByObjectBulkUpsertPreviewResponseResultsItemError(TypedDict):
    code: NotRequired[str]
    details: NotRequired[object]
    message: NotRequired[str]


class PostRecordsByObjectBulkUpsertPreviewResponseResultsItemWarningsItem(TypedDict):
    code: NotRequired[str]
    message: NotRequired[str]


class PostRecordsByObjectBulkUpsertPreviewResponseResultsItem(TypedDict):
    candidates: NotRequired[list[str]]
    conflicts: NotRequired[list[PostRecordsByObjectBulkUpsertPreviewResponseResultsItemConflictsItem]]
    error: NotRequired[PostRecordsByObjectBulkUpsertPreviewResponseResultsItemError]
    filled: NotRequired[list[str]]
    id: NotRequired[str]
    index: NotRequired[int]
    matched_by: NotRequired[str]
    of_index: NotRequired[int]
    reason: NotRequired[str]
    status: NotRequired[str]
    warnings: NotRequired[list[PostRecordsByObjectBulkUpsertPreviewResponseResultsItemWarningsItem]]


class PostRecordsByObjectBulkUpsertPreviewResponse(TypedDict):
    dry_run: NotRequired[bool]
    duplicate_check: NotRequired[str]
    results: NotRequired[list[PostRecordsByObjectBulkUpsertPreviewResponseResultsItem]]
    summary: NotRequired[dict[str, int]]


class RecordVariant1ChannelsItem(TypedDict):
    handle: NotRequired[str | None]
    id: NotRequired[str]
    platform: NotRequired[str | None]


class RecordVariant1ResolvedFrom(TypedDict):
    """Present only when the requested id resolved to a different record (reason: merged | alias)."""

    id: NotRequired[str]
    reason: NotRequired[str]


class RecordVariant1Values(TypedDict):
    blacklisted: NotRequired[object]
    """boolean"""
    custom_fields: NotRequired[object]
    """Deprecated: always {}. A contact's own fields are workspace fields, listed with this table's other fields. Removed on or after 2027-06-03. (read-only)
    Deprecated.
    """
    email: NotRequired[object]
    """email (create-only)"""
    emails: NotRequired[object]
    """Every email address on the person's channels, lower-cased and sorted; read-only. `email` is the primary one. (read-only)"""
    first_name: NotRequired[object]
    """text"""
    last_contacted_at: NotRequired[object]
    """datetime (read-only)"""
    last_name: NotRequired[object]
    """text"""
    location: NotRequired[object]
    """location"""
    message_count: NotRequired[object]
    """integer (read-only)"""
    organizations: NotRequired[object]
    """text_list"""
    phone: NotRequired[object]
    """Accepts an international phone number starting with +; stores E.164. (create-only)"""
    platforms: NotRequired[object]
    """text_list (read-only)"""
    relationship: NotRequired[object]
    """select"""
    tags: NotRequired[object]
    """tags"""
    username: NotRequired[object]
    """text (read-only)"""
    usernames: NotRequired[object]
    """text_list (read-only)"""


RecordVariant1 = TypedDict(
    "RecordVariant1",
    {
        "channels": NotRequired['list[RecordVariant1ChannelsItem]'],
        "created_at": 'str | None',
        "deleted_at": 'str | None',
        # Present when the workspace has team fields: each workspace field's scope, team (the workspace's one value for this person) or mine (your own).
        "field_scopes": NotRequired['dict[str, Literal["team", "mine"]]'],
        "id": 'str',
        "object": 'Literal["contacts"]',
        # Present only when the requested id resolved to a different record (reason: merged | alias).
        "resolved_from": NotRequired['RecordVariant1ResolvedFrom'],
        "updated_at": 'str | None',
        "values": 'RecordVariant1Values',
    },
)


class RecordVariant2ResolvedFrom(TypedDict):
    """Present only when the requested id resolved to a different record (reason: merged | alias)."""

    id: NotRequired[str]
    reason: NotRequired[str]


class RecordVariant2SourcesItem(TypedDict):
    account: NotRequired[str | None]
    batch_id: NotRequired[str | None]
    external_id: NotRequired[str]
    first_seen_at: NotRequired[str]
    kind: NotRequired[Literal["sheet", "csv", "attio", "hubspot", "salesforce", "api", "mcp", "app"]]
    last_seen_at: NotRequired[str]
    ref: NotRequired[object]


class RecordVariant2Values(TypedDict):
    aliases: NotRequired[object]
    """Other names the company is known by. (read-only)"""
    canonical_company_id: NotRequired[object]
    """id (read-only)"""
    confirmed_at: NotRequired[object]
    """datetime (read-only)"""
    custom_fields: NotRequired[object]
    """string_map"""
    domain: NotRequired[object]
    """The primary domain, the first of `domains`. Accepts a hostname, URL or email address; stores the bare hostname, and a write replaces the primary while the other domains stay."""
    domains: NotRequired[object]
    """Every domain the company holds, the primary first. (read-only)"""
    name: NotRequired[object]
    """text"""
    source: NotRequired[object]
    """select (read-only)"""
    source_ref: NotRequired[object]
    """text (read-only)"""
    status: NotRequired[object]
    """select"""
    website_url: NotRequired[object]
    """Accepts an HTTP(S) website URL or hostname; stores a normalized https:// URL."""


RecordVariant2 = TypedDict(
    "RecordVariant2",
    {
        "created_at": 'str | None',
        "deleted_at": 'str | None',
        "id": 'str',
        "object": 'Literal["companies"]',
        # Present only when the requested id resolved to a different record (reason: merged | alias).
        "resolved_from": NotRequired['RecordVariant2ResolvedFrom'],
        "sources": NotRequired['list[RecordVariant2SourcesItem]'],
        "updated_at": 'str | None',
        "values": 'RecordVariant2Values',
    },
)


class RecordVariant3ResolvedFrom(TypedDict):
    """Present only when the requested id resolved to a different record (reason: merged | alias)."""

    id: NotRequired[str]
    reason: NotRequired[str]


class RecordVariant3SourcesItem(TypedDict):
    account: NotRequired[str | None]
    batch_id: NotRequired[str | None]
    external_id: NotRequired[str]
    first_seen_at: NotRequired[str]
    kind: NotRequired[Literal["sheet", "csv", "attio", "hubspot", "salesforce", "api", "mcp", "app"]]
    last_seen_at: NotRequired[str]
    ref: NotRequired[object]


class RecordVariant3Values(TypedDict):
    close_date: NotRequired[object]
    """date"""
    closed_at: NotRequired[object]
    """datetime (read-only)"""
    company_id: NotRequired[object]
    """reference"""
    currency: NotRequired[object]
    """currency"""
    custom_fields: NotRequired[object]
    """string_map"""
    deal_type: NotRequired[object]
    """text (read-only)"""
    lot_id: NotRequired[object]
    """id (read-only)"""
    notes: NotRequired[object]
    """long_text"""
    pipeline_id: NotRequired[object]
    """id (read-only)"""
    probability: NotRequired[object]
    """percent"""
    product_id: NotRequired[object]
    """id (read-only)"""
    promoted_at: NotRequired[object]
    """datetime (read-only)"""
    stage: NotRequired[object]
    """A stage key of the deal's pipeline. Describing the deals table lists the workspace's default pipeline: options holds its stage keys in board order, option_labels their labels, option_terminal the closing stages (won, lost or stale). A deal on another pipeline is checked against that pipeline's own stages."""
    status: NotRequired[object]
    """select (read-only)"""
    title: NotRequired[object]
    """text"""
    value_cents: NotRequired[object]
    """money_cents"""
    variant_id: NotRequired[object]
    """id (read-only)"""


RecordVariant3 = TypedDict(
    "RecordVariant3",
    {
        "created_at": 'str | None',
        "deleted_at": 'str | None',
        "id": 'str',
        "object": 'Literal["deals"]',
        # Present only when the requested id resolved to a different record (reason: merged | alias).
        "resolved_from": NotRequired['RecordVariant3ResolvedFrom'],
        "sources": NotRequired['list[RecordVariant3SourcesItem]'],
        "updated_at": 'str | None',
        "values": 'RecordVariant3Values',
    },
)


class RecordVariant4ResolvedFrom(TypedDict):
    """Present only when the requested id resolved to a different record (reason: merged | alias)."""

    id: NotRequired[str]
    reason: NotRequired[str]


RecordVariant4 = TypedDict(
    "RecordVariant4",
    {
        "created_at": NotRequired['str | None'],
        "deleted_at": NotRequired['str | None'],
        "id": 'str',
        "object": 'str',
        # Present only when the requested id resolved to a different record (reason: merged | alias).
        "resolved_from": NotRequired['RecordVariant4ResolvedFrom'],
        "updated_at": NotRequired['str | None'],
        "values": 'dict[str, object]',
    },
)


Record: TypeAlias = RecordVariant1 | RecordVariant2 | RecordVariant3 | RecordVariant4


class ShareFile(TypedDict):
    id: NotRequired[str]
    """The file id."""
    name: NotRequired[str | None]


class Share(TypedDict):
    access_policy: NotRequired[Literal["public", "workspace"]]
    """public: anyone with the link. workspace: only signed-in members of the workspace (set in the app)."""
    allow_downloads: NotRequired[bool]
    created_at: NotRequired[str]
    display_title: NotRequired[str | None]
    """The name visitors see instead of the file's own; null for the file's own."""
    expires_at: NotRequired[str | None]
    file: NotRequired[ShareFile]
    id: NotRequired[str]
    password_protected: NotRequired[bool]
    """Whether visitors must enter a password. The password itself is never answered."""
    require_email: NotRequired[bool]
    revoked_at: NotRequired[str | None]
    status: NotRequired[Literal["active", "paused", "expired", "revoked"]]
    """paused is set in the app."""
    url: NotRequired[str]
    """The address to hand out. Anyone who has it can open the link, so treat it as a secret until you share it."""
    verify_email: NotRequired[bool]
    view_count: NotRequired[int]
    visit_limit: NotRequired[int | None]
    watermark: NotRequired[bool]


class DeleteDealsByIdContactsByPartyIdResponse(TypedDict):
    party: NotRequired[Party]
    removed: NotRequired[bool]


class DeleteRecordsByObjectByIdResponse(TypedDict):
    already_deleted: NotRequired[bool]
    record: NotRequired[Record]


class GetChatsResponseChatsItem(TypedDict):
    channels: NotRequired[list[str]]
    contact_id: NotRequired[str]
    first_seen_at: NotRequired[str | None]
    """When Pantheon first saw this chat. For a chat that existed before your first sync, the first-sync date."""
    last_message_at: NotRequired[str | None]
    name: NotRequired[str | None]
    preview: NotRequired[str | None]
    type: NotRequired[Literal["private", "saved", "group", "supergroup", "channel", "broadcast", "community", None]]


class GetChatsResponseWindow(TypedDict):
    since: NotRequired[str | None]
    until: NotRequired[str | None]


class GetChatsResponse(TypedDict):
    chats: NotRequired[list[GetChatsResponseChatsItem]]
    freshness: NotRequired[Freshness]
    """How fresh the result is, per channel it covers: the last upload received from this account's device (WhatsApp, iMessage), or the last Telegram sync. Not the newest message: a device that is on but quiet may have nothing to upload."""
    next_cursor: NotRequired[str | None]
    window: NotRequired[GetChatsResponseWindow]


class GetChatsByContactIdMessagesResponseMessagesItemFilesItem(TypedDict):
    file_id: NotRequired[str]
    file_name: NotRequired[str | None]
    kind: NotRequired[str | None]


class GetChatsByContactIdMessagesResponseMessagesItem(TypedDict):
    at: NotRequired[str]
    channel: NotRequired[str | None]
    files: NotRequired[list[GetChatsByContactIdMessagesResponseMessagesItemFilesItem]]
    from_me: NotRequired[bool]
    id: NotRequired[str]
    kind: NotRequired[str]
    """A system message's kind (member_joined, message_pinned, title_changed, …, or unknown), and its text says what happened. Absent on text and media messages."""
    sender: NotRequired[str | None]
    text: NotRequired[str | None]
    type: NotRequired[str | None]


class GetChatsByContactIdMessagesResponseTarget(TypedDict):
    channels: NotRequired[list[str]]
    kind: NotRequired[Literal["person", "channel", "group"]]


class GetChatsByContactIdMessagesResponseWindow(TypedDict):
    since: NotRequired[str | None]
    until: NotRequired[str | None]


class GetChatsByContactIdMessagesResponse(TypedDict):
    freshness: NotRequired[Freshness]
    """How fresh the result is, per channel it covers: the last upload received from this account's device (WhatsApp, iMessage), or the last Telegram sync. Not the newest message: a device that is on but quiet may have nothing to upload."""
    has_more: NotRequired[bool]
    messages: NotRequired[list[GetChatsByContactIdMessagesResponseMessagesItem]]
    next_cursor: NotRequired[str | None]
    target: NotRequired[GetChatsByContactIdMessagesResponseTarget]
    window: NotRequired[GetChatsByContactIdMessagesResponseWindow]


class GetChatsSearchResponseMessagesItemChat(TypedDict):
    """The chat the message is in, with no identifier."""

    name: NotRequired[str | None]
    """The chat's name; null when it has none."""
    type: NotRequired[str | None]
    """The chat's type as GET /v1/chats shows it (saved for Telegram Saved Messages); null when unknown."""


class GetChatsSearchResponseMessagesItem(TypedDict):
    at: NotRequired[str]
    channel: NotRequired[str | None]
    chat: NotRequired[GetChatsSearchResponseMessagesItemChat]
    """The chat the message is in, with no identifier."""
    contact_id: NotRequired[str | None]
    from_me: NotRequired[bool]
    id: NotRequired[str]
    kind: NotRequired[str]
    """A system message's kind (member_joined, message_pinned, title_changed, …, or unknown), and its text says what happened. Absent on text and media messages."""
    sender: NotRequired[str | None]
    text: NotRequired[str | None]
    type: NotRequired[str | None]


class GetChatsSearchResponseWindow(TypedDict):
    since: NotRequired[str | None]
    until: NotRequired[str | None]


class GetChatsSearchResponse(TypedDict):
    freshness: NotRequired[Freshness]
    """How fresh the result is, per channel it covers: the last upload received from this account's device (WhatsApp, iMessage), or the last Telegram sync. Not the newest message: a device that is on but quiet may have nothing to upload."""
    matched_in: NotRequired[Literal["channel", "person", "all", None]]
    messages: NotRequired[list[GetChatsSearchResponseMessagesItem]]
    mode: NotRequired[Literal["fts", "substring", None]]
    truncated: NotRequired[bool]
    window: NotRequired[GetChatsSearchResponseWindow]


class GetContactsByIdNotesResponseNotesItem(TypedDict):
    created_at: NotRequired[str | None]
    id: NotRequired[str | None]
    owner_profile_id: NotRequired[str | None]
    text: NotRequired[str]


class GetContactsByIdNotesResponse(TypedDict):
    contact_id: NotRequired[str]
    notes: NotRequired[list[GetContactsByIdNotesResponseNotesItem]]
    truncated: NotRequired[bool]


class GetDealsByIdContactsResponseRolesItem(TypedDict):
    key: NotRequired[str]
    label: NotRequired[str]
    source: NotRequired[Literal["deal_type", "sales", "workspace"]]


class GetDealsByIdContactsResponse(TypedDict):
    parties: NotRequired[list[Party]]
    roles: NotRequired[list[GetDealsByIdContactsResponseRolesItem]]
    truncated: NotRequired[bool]


class GetEmailMessagesByMessageIdFilesByFileIdResponseAttachment(TypedDict):
    file_id: NotRequired[str]
    message_id: NotRequired[str]
    mime_type: NotRequired[str | None]
    name: NotRequired[str | None]
    role: NotRequired[str]


class GetEmailMessagesByMessageIdFilesByFileIdResponseLink(TypedDict):
    """format=link: a signed link to the original file."""

    expires_at: NotRequired[str]
    mime_type: NotRequired[str | None]
    size: NotRequired[int | None]
    url: NotRequired[str]
    """Good until expires_at (about 5 minutes); fetch it without your key."""


class GetEmailMessagesByMessageIdFilesByFileIdResponseTextChunksItem(TypedDict):
    heading: NotRequired[str | None]
    page: NotRequired[int | None]
    position: NotRequired[int]
    text: NotRequired[str]
    tokens: NotRequired[int]


class GetEmailMessagesByMessageIdFilesByFileIdResponseText(TypedDict):
    """format=text: one page of the file's text, as GET /v1/files/{id}/text answers it."""

    chunks: NotRequired[list[GetEmailMessagesByMessageIdFilesByFileIdResponseTextChunksItem]]
    file_id: NotRequired[str]
    file_name: NotRequired[str | None]
    kind: NotRequired[str | None]
    mime_type: NotRequired[str | None]
    next_cursor: NotRequired[str | None]
    tokens_returned: NotRequired[int]
    total_chunks: NotRequired[int | None]
    total_tokens: NotRequired[int | None]
    version: NotRequired[int]


class GetEmailMessagesByMessageIdFilesByFileIdResponse(TypedDict):
    attachment: NotRequired[GetEmailMessagesByMessageIdFilesByFileIdResponseAttachment]
    format: NotRequired[Literal["text", "link"]]
    link: NotRequired[GetEmailMessagesByMessageIdFilesByFileIdResponseLink]
    """format=link: a signed link to the original file."""
    text: NotRequired[GetEmailMessagesByMessageIdFilesByFileIdResponseText]
    """format=text: one page of the file's text, as GET /v1/files/{id}/text answers it."""


class GetEmailThreadsResponseLimited(TypedDict):
    reason: NotRequired[str | None]
    since: NotRequired[str | None]
    upgrade_url: NotRequired[str | None]


GetEmailThreadsResponseThreadsItem = TypedDict(
    "GetEmailThreadsResponseThreadsItem",
    {
        # With q, the matched message's sender; else the thread's first participant.
        "from": NotRequired['str | None'],
        "latest_message_at": NotRequired['str | None'],
        "message_count": NotRequired['int | None'],
        # With q, the words around the match; else the thread's latest snippet.
        "snippet": NotRequired['str | None'],
        "subject": NotRequired['str | None'],
        # Pass it to GET /v1/email/threads/{id}.
        "thread_id": NotRequired['str'],
        "unread": NotRequired['bool | None'],
    },
)


class GetEmailThreadsResponse(TypedDict):
    limited: NotRequired[GetEmailThreadsResponseLimited | None]
    threads: NotRequired[list[GetEmailThreadsResponseThreadsItem]]


class GetEmailThreadsByIdResponseLimited(TypedDict):
    reason: NotRequired[str | None]
    since: NotRequired[str | None]
    upgrade_url: NotRequired[str | None]


class GetEmailThreadsByIdResponseThreadMessagesItemAttachmentsItem(TypedDict):
    file_id: NotRequired[str]
    """Pass it with the message id to GET /v1/email/messages/{messageId}/files/{fileId}."""
    mime_type: NotRequired[str | None]
    name: NotRequired[str | None]
    role: NotRequired[str]
    """attachment, or inline (an image shown in the message body)."""
    size: NotRequired[int | None]
    """Bytes, or null when never measured."""


class GetEmailThreadsByIdResponseThreadMessagesItemToItem(TypedDict):
    email: NotRequired[str]


class GetEmailThreadsByIdResponseThreadMessagesItem(TypedDict):
    attachments: NotRequired[list[GetEmailThreadsByIdResponseThreadMessagesItemAttachmentsItem] | None]
    """Inline images first, then attachments. null when the files could not be read this time: not read, which is not "none" (read the thread again)."""
    body_text: NotRequired[str | None]
    """Plain text, cut at about 6 KB."""
    from_email: NotRequired[str | None]
    from_name: NotRequired[str | None]
    message_id: NotRequired[str]
    sent_at: NotRequired[str | None]
    subject: NotRequired[str | None]
    to: NotRequired[list[GetEmailThreadsByIdResponseThreadMessagesItemToItem]]


class GetEmailThreadsByIdResponseThread(TypedDict):
    message_count: NotRequired[int]
    messages: NotRequired[list[GetEmailThreadsByIdResponseThreadMessagesItem]]
    """Oldest first."""
    thread_id: NotRequired[str]


class GetEmailThreadsByIdResponse(TypedDict):
    limited: NotRequired[GetEmailThreadsByIdResponseLimited | None]
    thread: NotRequired[GetEmailThreadsByIdResponseThread]


class GetFilesByIdTextResponseChunksItem(TypedDict):
    heading: NotRequired[str | None]
    page: NotRequired[int | None]
    position: NotRequired[int]
    text: NotRequired[str]
    tokens: NotRequired[int]


class GetFilesByIdTextResponse(TypedDict):
    chunks: NotRequired[list[GetFilesByIdTextResponseChunksItem]]
    file_id: NotRequired[str]
    file_name: NotRequired[str | None]
    kind: NotRequired[str | None]
    mime_type: NotRequired[str | None]
    next_cursor: NotRequired[str | None]
    tokens_returned: NotRequired[int]
    total_chunks: NotRequired[int | None]
    total_tokens: NotRequired[int | None]
    version: NotRequired[int]


class GetFilesSearchResponseResultsItem(TypedDict):
    channel: NotRequired[str | None]
    chat_contact_id: NotRequired[str | None]
    contact_id: NotRequired[str | None]
    download_path: NotRequired[str | None]
    end_ms: NotRequired[int | None]
    file_id: NotRequired[str]
    file_name: NotRequired[str | None]
    kind: NotRequired[str | None]
    location: NotRequired[str | None]
    message_id: NotRequired[str | None]
    mime_type: NotRequired[str | None]
    page: NotRequired[int | None]
    score: NotRequired[float]
    sent_at: NotRequired[str | None]
    snippet: NotRequired[str]
    source_type: NotRequired[str | None]
    start_ms: NotRequired[int | None]
    total_chunks: NotRequired[int | None]
    total_tokens: NotRequired[int | None]


class GetFilesSearchResponseWindow(TypedDict):
    since: NotRequired[str | None]
    until: NotRequired[str | None]


class GetFilesSearchResponse(TypedDict):
    has_more: NotRequired[bool]
    mode: NotRequired[Literal["hybrid", "lexical", "list"]]
    next_cursor: NotRequired[str | None]
    results: NotRequired[list[GetFilesSearchResponseResultsItem]]
    window: NotRequired[GetFilesSearchResponseWindow]


class GetMeetingsResponseLimited(TypedDict):
    reason: NotRequired[str | None]
    since: NotRequired[str | None]
    upgrade_url: NotRequired[str | None]


class GetMeetingsResponseMeetingsItemParticipantsItem(TypedDict):
    company: NotRequired[str | None]
    email: NotRequired[str | None]
    name: NotRequired[str | None]


class GetMeetingsResponseMeetingsItem(TypedDict):
    archived: NotRequired[bool | None]
    duration_min: NotRequired[float | None]
    ended_at: NotRequired[str | None]
    has_transcript: NotRequired[bool | None]
    id: NotRequired[str]
    note_id: NotRequired[str | None]
    """The note recorded with this meeting (GET /v1/notes/:id); null when none."""
    organizer: NotRequired[str | None]
    participants: NotRequired[list[GetMeetingsResponseMeetingsItemParticipantsItem]]
    sources: NotRequired[list[str]]
    """The providers this meeting was assembled from."""
    started_at: NotRequired[str | None]
    summary: NotRequired[str | None]
    """The meeting summary (markdown when summary_is_markdown); null when no source carries one."""
    summary_is_markdown: NotRequired[bool | None]
    title: NotRequired[str | None]


class GetMeetingsResponse(TypedDict):
    has_more: NotRequired[bool]
    limited: NotRequired[GetMeetingsResponseLimited | None]
    meetings: NotRequired[list[GetMeetingsResponseMeetingsItem]]
    next_cursor: NotRequired[str | None]


class GetMeetingsByIdResponseMeetingParticipantsItem(TypedDict):
    company: NotRequired[str | None]
    email: NotRequired[str | None]
    name: NotRequired[str | None]


class GetMeetingsByIdResponseMeetingRelatedChatsItem(TypedDict):
    channel: NotRequired[str | None]
    chat_id: NotRequired[str | None]
    last_message_at: NotRequired[str | None]
    title: NotRequired[str | None]


class GetMeetingsByIdResponseMeetingTranscriptItemLinesItem(TypedDict):
    speaker: NotRequired[str | None]
    start_time: NotRequired[str | None]
    text: NotRequired[str | None]


class GetMeetingsByIdResponseMeetingTranscriptItem(TypedDict):
    lines: NotRequired[list[GetMeetingsByIdResponseMeetingTranscriptItemLinesItem]]
    source: NotRequired[str | None]
    uploaded: NotRequired[bool | None]


class GetMeetingsByIdResponseMeeting(TypedDict):
    archived: NotRequired[bool | None]
    duration_min: NotRequired[float | None]
    ended_at: NotRequired[str | None]
    has_transcript: NotRequired[bool | None]
    id: NotRequired[str]
    next_transcript_offset: NotRequired[int | None]
    note_id: NotRequired[str | None]
    """The note recorded with this meeting (GET /v1/notes/:id); null when none."""
    organizer: NotRequired[str | None]
    participants: NotRequired[list[GetMeetingsByIdResponseMeetingParticipantsItem]]
    related_chats: NotRequired[list[GetMeetingsByIdResponseMeetingRelatedChatsItem]]
    """Present only for a key that also holds read and the contacts read grant."""
    sources: NotRequired[list[str]]
    """The providers this meeting was assembled from."""
    started_at: NotRequired[str | None]
    summary: NotRequired[str | None]
    """The meeting summary (markdown when summary_is_markdown); null when no source carries one."""
    summary_is_markdown: NotRequired[bool | None]
    title: NotRequired[str | None]
    transcript: NotRequired[list[GetMeetingsByIdResponseMeetingTranscriptItem]]
    transcript_total_lines: NotRequired[int | None]
    transcript_truncated: NotRequired[bool | None]


class GetMeetingsByIdResponseTranscriptAround(TypedDict):
    kind: NotRequired[str | None]
    line: NotRequired[int | None]
    offset: NotRequired[int | None]
    passage_id: NotRequired[str | None]


class GetMeetingsByIdResponse(TypedDict):
    meeting: NotRequired[GetMeetingsByIdResponseMeeting]
    transcript_around: NotRequired[GetMeetingsByIdResponseTranscriptAround]


class GetMeetingsSearchResponseMeetingsItemParticipantsItem(TypedDict):
    company: NotRequired[str | None]
    email: NotRequired[str | None]
    name: NotRequired[str | None]


class GetMeetingsSearchResponseMeetingsItemPassagesItem(TypedDict):
    end_ms: NotRequired[int | None]
    kind: NotRequired[str | None]
    passage_id: NotRequired[str]
    """Pass as around_passage to GET /v1/meetings/:id to open the transcript there."""
    snippet: NotRequired[str]
    speakers: NotRequired[list[str]]
    start_ms: NotRequired[int | None]


class GetMeetingsSearchResponseMeetingsItem(TypedDict):
    archived: NotRequired[bool | None]
    duration_min: NotRequired[float | None]
    ended_at: NotRequired[str | None]
    has_transcript: NotRequired[bool | None]
    id: NotRequired[str]
    note_id: NotRequired[str | None]
    """The note recorded with this meeting (GET /v1/notes/:id); null when none."""
    organizer: NotRequired[str | None]
    participants: NotRequired[list[GetMeetingsSearchResponseMeetingsItemParticipantsItem]]
    passages: NotRequired[list[GetMeetingsSearchResponseMeetingsItemPassagesItem]]
    score: NotRequired[float]
    sources: NotRequired[list[str]]
    """The providers this meeting was assembled from."""
    started_at: NotRequired[str | None]
    summary: NotRequired[str | None]
    """The meeting summary (markdown when summary_is_markdown); null when no source carries one."""
    summary_is_markdown: NotRequired[bool | None]
    title: NotRequired[str | None]


class GetMeetingsSearchResponse(TypedDict):
    meetings: NotRequired[list[GetMeetingsSearchResponseMeetingsItem]]
    mode: NotRequired[Literal["hybrid", "lexical"]]


class GetMessagesSendsByIdResponseSend(TypedDict):
    failure_reason: NotRequired[str | None]
    """Why it failed; null unless status is failed. New reasons can be added."""
    id: NotRequired[str]
    status: NotRequired[Literal["sending", "sent", "failed", "unconfirmed"]]
    """unconfirmed: the device could not say whether it went out."""
    updated_at: NotRequired[str]


class GetMessagesSendsByIdResponse(TypedDict):
    channel: NotRequired[str]
    device: NotRequired[str | None]
    """Which of your devices sends it: mobile or desktop; null when not known yet."""
    send: NotRequired[GetMessagesSendsByIdResponseSend]


class GetNotesResponseLimited(TypedDict):
    reason: NotRequired[str | None]
    since: NotRequired[str | None]
    upgrade_url: NotRequired[str | None]


class GetNotesResponseNotesItemFoldersItem(TypedDict):
    id: NotRequired[str]
    name: NotRequired[str]
    path: NotRequired[str]
    """The folder's full path, root first, e.g. "Clients / Acme"."""


class GetNotesResponseNotesItem(TypedDict):
    created_at: NotRequired[str]
    folders: NotRequired[list[GetNotesResponseNotesItemFoldersItem]]
    """The folders the note is in, first folder first. A folder that was deleted is left out."""
    icon: NotRequired[str | None]
    id: NotRequired[str]
    snippet: NotRequired[str]
    """The first ~200 characters of the body as plain text."""
    title: NotRequired[str]
    updated_at: NotRequired[str]
    """When the note last changed. Opaque version stamp: compare it as text, never reformat it."""


class GetNotesResponse(TypedDict):
    has_more: NotRequired[bool]
    limited: NotRequired[GetNotesResponseLimited | None]
    next_cursor: NotRequired[str | None]
    notes: NotRequired[list[GetNotesResponseNotesItem]]


class GetNotesByIdResponseNoteAttendeesItem(TypedDict):
    email: NotRequired[str]
    name: NotRequired[str]


class GetNotesByIdResponseNoteFoldersItem(TypedDict):
    id: NotRequired[str]
    name: NotRequired[str]
    path: NotRequired[str]
    """The folder's full path, root first, e.g. "Clients / Acme"."""


class GetNotesByIdResponseNote(TypedDict):
    attendees: NotRequired[list[GetNotesByIdResponseNoteAttendeesItem]]
    created_at: NotRequired[str]
    deleted: NotRequired[bool]
    folders: NotRequired[list[GetNotesByIdResponseNoteFoldersItem]]
    """The folders the note is in, first folder first. A folder that was deleted is left out."""
    icon: NotRequired[str | None]
    id: NotRequired[str]
    summary: NotRequired[str | None]
    """The AI meeting summary, markdown, or null."""
    text: NotRequired[str]
    """The body, markdown."""
    title: NotRequired[str]
    updated_at: NotRequired[str]
    """When the note last changed. Opaque version stamp: compare it as text, never reformat it."""


class GetNotesByIdResponseTranscriptItemLinesItem(TypedDict):
    speaker: NotRequired[str | None]
    start_time: NotRequired[str | None]
    text: NotRequired[str | None]


class GetNotesByIdResponseTranscriptItem(TypedDict):
    lines: NotRequired[list[GetNotesByIdResponseTranscriptItemLinesItem]]
    source: NotRequired[str | None]
    uploaded: NotRequired[bool | None]


class GetNotesByIdResponse(TypedDict):
    next_transcript_offset: NotRequired[int | None]
    note: NotRequired[GetNotesByIdResponseNote]
    transcript: NotRequired[list[GetNotesByIdResponseTranscriptItem] | None]
    transcript_total_lines: NotRequired[int | None]
    transcript_truncated: NotRequired[bool | None]


class GetNotesFoldersResponseFoldersItem(TypedDict):
    description: NotRequired[str | None]
    icon: NotRequired[str | None]
    id: NotRequired[str]
    name: NotRequired[str]
    parent_id: NotRequired[str | None]
    """The listed folder this one sits in; null at the top level, or when its parent is not listed (deleted)."""
    path: NotRequired[str]
    """The folder's full path, root first, e.g. "Clients / Acme"."""
    updated_at: NotRequired[str]


class GetNotesFoldersResponse(TypedDict):
    folders: NotRequired[list[GetNotesFoldersResponseFoldersItem]]


GetRByHashResponse: TypeAlias = str


class GetRecordsByObjectResponse(TypedDict):
    data: NotRequired[list[Record]]
    has_more: NotRequired[bool]
    next_cursor: NotRequired[str | None]


class GetRecordsByObjectBulkByJobIdResponseError(TypedDict):
    code: NotRequired[str]
    message: NotRequired[str]


class GetRecordsByObjectBulkByJobIdResponseSkippedItem(TypedDict):
    count: NotRequired[int]
    reason: NotRequired[str]


GetRecordsByObjectBulkByJobIdResponse = TypedDict(
    "GetRecordsByObjectBulkByJobIdResponse",
    {
        "error": NotRequired['GetRecordsByObjectBulkByJobIdResponseError'],
        "job_id": NotRequired['str'],
        "matched": NotRequired['int | None'],
        "object": NotRequired['str'],
        "skipped": NotRequired['list[GetRecordsByObjectBulkByJobIdResponseSkippedItem]'],
        "state": NotRequired['Literal["queued", "running", "completed", "failed"]'],
        "updated": NotRequired['int'],
    },
)


class GetRecordsByObjectByIdBacklinksResponseBacklinksItemField(TypedDict):
    api_name: NotRequired[str]
    id: NotRequired[str]
    label: NotRequired[str]


class GetRecordsByObjectByIdBacklinksResponseBacklinksItemRecordsItem(TypedDict):
    accessible: NotRequired[bool | None]
    deleted: NotRequired[bool | None]
    id: NotRequired[str | None]
    name: NotRequired[str | None]


GetRecordsByObjectByIdBacklinksResponseBacklinksItemSource = TypedDict(
    "GetRecordsByObjectByIdBacklinksResponseBacklinksItemSource",
    {
        "label": NotRequired['str'],
        "object": NotRequired['str'],
    },
)


class GetRecordsByObjectByIdBacklinksResponseBacklinksItem(TypedDict):
    count: NotRequired[int]
    field: NotRequired[GetRecordsByObjectByIdBacklinksResponseBacklinksItemField]
    records: NotRequired[list[GetRecordsByObjectByIdBacklinksResponseBacklinksItemRecordsItem]]
    source: NotRequired[GetRecordsByObjectByIdBacklinksResponseBacklinksItemSource]
    truncated: NotRequired[bool]


class GetRecordsByObjectByIdBacklinksResponseDealPartiesRecordsItem(TypedDict):
    id: NotRequired[str]
    name: NotRequired[str | None]
    party_id: NotRequired[str]
    role: NotRequired[str]


class GetRecordsByObjectByIdBacklinksResponseDealParties(TypedDict):
    count: NotRequired[int]
    records: NotRequired[list[GetRecordsByObjectByIdBacklinksResponseDealPartiesRecordsItem]]
    truncated: NotRequired[bool]


class GetRecordsByObjectByIdBacklinksResponse(TypedDict):
    backlinks: NotRequired[list[GetRecordsByObjectByIdBacklinksResponseBacklinksItem]]
    deal_parties: NotRequired[GetRecordsByObjectByIdBacklinksResponseDealParties]


class GetRecordsByObjectFieldsResponseDefaultSort(TypedDict):
    direction: NotRequired[str]
    field: NotRequired[str]


GetRecordsByObjectFieldsResponseFieldsItemReference = TypedDict(
    "GetRecordsByObjectFieldsResponseFieldsItemReference",
    {
        "multiple": NotRequired['bool'],
        "object": NotRequired['str'],
        "target_type_id": NotRequired['str'],
    },
)


class GetRecordsByObjectFieldsResponseFieldsItem(TypedDict):
    access: NotRequired[object]
    create_only: NotRequired[bool]
    deprecated: NotRequired[bool]
    description: NotRequired[str]
    filter_ops: NotRequired[list[str]]
    key: NotRequired[str]
    option_labels: NotRequired[dict[str, str]]
    option_terminal: NotRequired[dict[str, str]]
    options: NotRequired[list[object]]
    primary: NotRequired[bool]
    reference: NotRequired[GetRecordsByObjectFieldsResponseFieldsItemReference]
    required_on_create: NotRequired[bool]
    scope: NotRequired[Literal["team"]]
    sortable: NotRequired[bool]
    source: NotRequired[str]
    type: NotRequired[str]
    writable: NotRequired[bool]


class GetRecordsByObjectFieldsResponseLabel(TypedDict):
    plural: NotRequired[str]
    singular: NotRequired[str]


class GetRecordsByObjectFieldsResponseMatchKeysItem(TypedDict):
    key: NotRequired[str]
    opt_in: NotRequired[bool]


class GetRecordsByObjectFieldsResponseSources(TypedDict):
    kinds: NotRequired[list[Literal["sheet", "csv", "attio", "hubspot", "salesforce", "api", "mcp", "app"]]]


GetRecordsByObjectFieldsResponse = TypedDict(
    "GetRecordsByObjectFieldsResponse",
    {
        "default_match_on": NotRequired['list[str]'],
        "default_sort": NotRequired['GetRecordsByObjectFieldsResponseDefaultSort'],
        "description": NotRequired['str | None'],
        "fields": NotRequired['list[GetRecordsByObjectFieldsResponseFieldsItem]'],
        "id": NotRequired['str'],
        "kind": NotRequired['Literal["custom", "builtin"]'],
        "label": NotRequired['GetRecordsByObjectFieldsResponseLabel'],
        "match_keys": NotRequired['list[GetRecordsByObjectFieldsResponseMatchKeysItem]'],
        "object": NotRequired['str'],
        "searchable": NotRequired['bool'],
        "soft_delete": NotRequired['bool'],
        "sort_keys": NotRequired['list[str]'],
        "sources": NotRequired['GetRecordsByObjectFieldsResponseSources'],
    },
)


class GetSharesResponse(TypedDict):
    has_more: NotRequired[bool]
    next_cursor: NotRequired[str | None]
    shares: NotRequired[list[Share]]


class GetSharesByIdViewsResponseViewsItem(TypedDict):
    browser: NotRequired[str | None]
    city: NotRequired[str | None]
    country: NotRequired[str | None]
    device: NotRequired[str | None]
    downloads: NotRequired[int | None]
    email: NotRequired[str | None]
    """What the visitor entered, proven only on a link with verify_email; null when the link asked for none."""
    first_viewed_at: NotRequired[str]
    last_viewed_at: NotRequired[str]
    os: NotRequired[str | None]
    pages_viewed: NotRequired[int | None]
    """Different pages seen; null when there was too much activity to count."""
    referrer_host: NotRequired[str | None]
    """The site the visitor came from."""
    region: NotRequired[str | None]
    seconds_viewed: NotRequired[int | None]
    utm_medium: NotRequired[str | None]
    utm_source: NotRequired[str | None]


class GetSharesByIdViewsResponse(TypedDict):
    has_more: NotRequired[bool]
    next_cursor: NotRequired[str | None]
    views: NotRequired[list[GetSharesByIdViewsResponseViewsItem]]


class GetUsageResponseCredits(TypedDict):
    balance_cents: int | None


class GetUsageResponseIncluded(TypedDict):
    limit_cents: int
    percent_used: int | None
    remaining_cents: int | None
    used_cents: int | None


class GetUsageResponsePeriod(TypedDict):
    resets_at: str
    start: str


class GetUsageResponse(TypedDict):
    credits: NotRequired[GetUsageResponseCredits]
    included: GetUsageResponseIncluded
    period: GetUsageResponsePeriod
    state: Literal["ok", "near", "spent"] | None


class PatchRecordsByObjectByIdBody(TypedDict):
    values: NotRequired[dict[str, object]]
    """Field key → value. Keys and types: GET /v1/records/{object}/fields. At most 262144 characters serialized."""


PatchRecordsByObjectByIdResponse: TypeAlias = GetRecordsByObjectByIdResponse


class PatchSharesByIdBody(TypedDict):
    allow_downloads: NotRequired[object]
    """Optional: false to let visitors view the file but not download it."""
    display_title: NotRequired[object]
    """Optional: the name visitors see instead of the file's own, at most 120 characters, or null for the file's own."""
    expires_at: NotRequired[object]
    """Optional: when the link stops working, an ISO 8601 date and time in the future, or null for no end."""
    password: NotRequired[object]
    """Optional: a password visitors must enter, 8 to 128 characters and not a common one, or null for none."""
    require_email: NotRequired[object]
    """Optional: true to ask visitors for their email before the file opens."""
    verify_email: NotRequired[object]
    """Optional: true to prove that email with a one-time code; needs require_email."""
    visit_limit: NotRequired[object]
    """Optional: how many visits the link allows, a whole number from 1 to 1000000, or null for no limit."""
    watermark: NotRequired[object]
    """Optional: true to mark each page with the visitor and the time."""


PatchSharesByIdResponse: TypeAlias = GetSharesByIdResponse


class PostAiQueryBody(TypedDict):
    model: NotRequired[str]
    prompt: str


class PostAiQueryResponseUsage(TypedDict):
    input_tokens: NotRequired[int]
    output_tokens: NotRequired[int]


class PostAiQueryResponse(TypedDict):
    content: NotRequired[str]
    model: NotRequired[str]
    tool_calls: NotRequired[list[object]]
    usage: NotRequired[PostAiQueryResponseUsage]


class PostContactsByIdNotesBody(TypedDict):
    text: NotRequired[object]
    """The note, 1 to 2000 characters."""


class PostContactsByIdNotesResponseNote(TypedDict):
    created_at: NotRequired[str | None]
    id: NotRequired[str | None]
    owner_profile_id: NotRequired[str | None]
    text: NotRequired[str]


class PostContactsByIdNotesResponse(TypedDict):
    contact_id: NotRequired[str]
    note: NotRequired[PostContactsByIdNotesResponseNote]


class PostDealsByIdContactsBody(TypedDict):
    company_id: NotRequired[object]
    """A company id in the deal’s workspace. On its own."""
    contact_id: NotRequired[object]
    """A contact record id, a channel id, or a merged-away id. With or without label; never with company_id."""
    label: NotRequired[object]
    """A free-text name: on its own, a person with no contact record yet; with contact_id, the name teammates who cannot see the contact read."""
    role: NotRequired[object]
    """A role key the deal accepts (GET …/contacts lists them in roles[])."""


class PostDealsByIdContactsResponse(TypedDict):
    outcome: NotRequired[Literal["linked", "role_updated", "unchanged"]]
    party: NotRequired[Party]


PostEmailSendBody = TypedDict(
    "PostEmailSendBody",
    {
        # Optional agent tag, such as research: sends as your agent address (you+research@).
        "agent": NotRequired['object'],
        # Required. Plain text, 1 to 20000 characters. Line breaks are kept.
        "body": NotRequired['object'],
        # true checks who it would go out as and whether you may send, WITHOUT sending or charging the send.
        "dry_run": NotRequired['object'],
        # Optional. Your own address, or a shared address on the workspace's domain (support@) you were given. Absent sends as you.
        "from": NotRequired['object'],
        # Optional, at most 255 characters. Reuse it when retrying the same email; the Idempotency-Key header works too.
        "idempotency_key": NotRequired['object'],
        # Required. 1 to 200 characters.
        "subject": NotRequired['object'],
        # Required. The one address to send to (at most 320 characters).
        "to": NotRequired['object'],
    },
)


PostEmailSendResponse = TypedDict(
    "PostEmailSendResponse",
    {
        # The address it goes out as.
        "from": NotRequired['str | None'],
        # The queued send.
        "job_id": NotRequired['str | None'],
        # true when this same email was already queued in the same ten-minute window: nothing new was queued (job_id is null) and it is not charged again. Absent otherwise.
        "repeat": NotRequired['bool'],
        # true: the email is queued.
        "sent": NotRequired['bool'],
        "subject": NotRequired['str | None'],
        "to": NotRequired['str | None'],
        # true on a dry run: you may send this, and nothing was sent.
        "would_send": NotRequired['bool'],
    },
)


class PostMessagesSendBody(TypedDict):
    attachments: NotRequired[object]
    """Optional. 1 to 8 files, as objects: [{ "id": "…" }], each once. id is the file id POST /v1/uploads/{id}/finish answered: only a file you uploaded with a developer key in this workspace can be sent. Every file is checked before anything goes out."""
    contact_id: NotRequired[object]
    """Required. The chat to send to: a contact_id from GET /v1/chats or GET /v1/chats/search, or a contact record's id, when that chat is on one channel; or one channel's id from a contact record."""
    dry_run: NotRequired[object]
    """true checks who it goes to, on which channel, and whether you may send, WITHOUT sending or charging the send."""
    idempotency_key: NotRequired[object]
    """Optional, at most 255 characters. Reuse it when retrying the same message; the Idempotency-Key header works too."""
    text: NotRequired[object]
    """Required, unless attachments are sent, when it is their caption. 1 to 4096 UTF-16 code units (JavaScript's text.length: most characters count 1, most emoji 2 or more), sent as written."""


class PostMessagesSendResponseAttachmentsItem(TypedDict):
    id: NotRequired[str]
    """The file id."""
    mime_type: NotRequired[str | None]
    name: NotRequired[str | None]
    size: NotRequired[int | None]
    """Bytes."""


class PostMessagesSendResponseRefusal(TypedDict):
    """Dry run only, when would_send is false: what a real send would answer."""

    code: NotRequired[str]
    details: NotRequired[dict[str, object]]
    message: NotRequired[str]


class PostMessagesSendResponseSend(TypedDict):
    """The send. Absent on a dry run."""

    id: NotRequired[str | None]
    """The send's id. Read its status with GET /v1/messages/sends/{id} when status is sending."""
    status: NotRequired[Literal["sent", "sending"]]
    """sent: the channel accepted it, and there is no later status to read. sending: your phone or Mac is sending it (WhatsApp, iMessage); read the status by id."""


class PostMessagesSendResponseTo(TypedDict):
    id: NotRequired[str]
    """The contact_id you sent."""
    name: NotRequired[str | None]
    """The chat's name; null when it has none."""
    type: NotRequired[Literal["private", "saved", "group", "supergroup", "channel", "broadcast", "community", None]]
    """The chat's type, as GET /v1/chats shows it; null when unknown."""


class PostMessagesSendResponse(TypedDict):
    attachments: NotRequired[list[PostMessagesSendResponseAttachmentsItem]]
    """The files it carries, in order. Absent when it carries none."""
    channel: NotRequired[str | None]
    """The channel it goes out on, such as telegram. New channels can be added."""
    refusal: NotRequired[PostMessagesSendResponseRefusal]
    """Dry run only, when would_send is false: what a real send would answer."""
    send: NotRequired[PostMessagesSendResponseSend]
    """The send. Absent on a dry run."""
    to: NotRequired[PostMessagesSendResponseTo]
    would_send: NotRequired[bool]
    """Dry run only. Whether this would be sent; nothing was."""


class PostRecordsByObjectBody(TypedDict):
    values: NotRequired[dict[str, object]]
    """Field key → value. Keys and types: GET /v1/records/{object}/fields. At most 262144 characters serialized."""


class PostRecordsByObjectResponse(TypedDict):
    created: NotRequired[bool]
    record: NotRequired[Record]


class PostRecordsByObjectBulkBody(TypedDict):
    action: NotRequired[Literal["soft_delete"]]
    """soft_delete: delete every matched record (restorable with POST …/{id}/restore). Needs the key's `delete` scope."""
    dry_run: NotRequired[bool]
    """true (the default): return the match count and a sample of ids, write nothing. false: queue the change (requires an Idempotency-Key header)."""
    filter: NotRequired[dict[str, object]]
    """Which records to change: the filter GET /v1/records/{object} takes, as a JSON object (required, not empty). Only live records match."""
    set: NotRequired[dict[str, object]]
    """Field key → value to write on every matched record, as PATCH /v1/records/{object}/{id} takes it. At most 262144 characters serialized. Give set or action, not both."""


PostRecordsByObjectBulkResponse = TypedDict(
    "PostRecordsByObjectBulkResponse",
    {
        "dry_run": NotRequired['bool'],
        "job_id": NotRequired['str | None'],
        "matched": NotRequired['int'],
        "object": NotRequired['str'],
        "sample": NotRequired['list[str]'],
        "state": NotRequired['str'],
    },
)


PostRecordsByObjectBulkUpsertResponse: TypeAlias = PostRecordsByObjectBulkUpsertPreviewResponse


PostRecordsByObjectBulkUpsertPreviewBody: TypeAlias = PostRecordsByObjectBulkUpsertBody


class PostRecordsByObjectBulkUpsertStageBody(TypedDict):
    batch_id: NotRequired[object]
    """Optional UUID import run id"""
    match_on: NotRequired[object]
    """Array of the table's match keys, in precedence order (default: the table's own)."""
    mode: NotRequired[object]
    """upsert (default) | create_only | update_only"""
    records: NotRequired[object]
    """Array of 1 to 500 rows { id?, values, source? } — values as in POST /v1/records/{object}; a deal or company source is { kind, external_id, account?, ref? }, where account (the Attio workspace, HubSpot portal or Salesforce org the id lives in) is required for attio, hubspot and salesforce and refused for the other kinds."""
    source: NotRequired[object]
    """Source kind, identity and optional label"""


class PostRecordsByObjectBulkUpsertStageResponseBatch(TypedDict):
    id: NotRequired[str]
    status: NotRequired[str]
    summary: NotRequired[dict[str, int]]


class PostRecordsByObjectBulkUpsertStageResponseResultsItemConflictsItem(TypedDict):
    current: NotRequired[object]
    field: NotRequired[str]
    incoming: NotRequired[object]


class PostRecordsByObjectBulkUpsertStageResponseResultsItemError(TypedDict):
    code: NotRequired[str]
    details: NotRequired[object]
    message: NotRequired[str]


class PostRecordsByObjectBulkUpsertStageResponseResultsItemWarningsItem(TypedDict):
    code: NotRequired[str]
    message: NotRequired[str]


class PostRecordsByObjectBulkUpsertStageResponseResultsItem(TypedDict):
    candidates: NotRequired[list[str]]
    conflicts: NotRequired[list[PostRecordsByObjectBulkUpsertStageResponseResultsItemConflictsItem]]
    error: NotRequired[PostRecordsByObjectBulkUpsertStageResponseResultsItemError]
    filled: NotRequired[list[str]]
    id: NotRequired[str]
    index: NotRequired[int]
    matched_by: NotRequired[str]
    of_index: NotRequired[int]
    reason: NotRequired[str]
    review_item_id: NotRequired[int]
    status: NotRequired[str]
    warnings: NotRequired[list[PostRecordsByObjectBulkUpsertStageResponseResultsItemWarningsItem]]


class PostRecordsByObjectBulkUpsertStageResponse(TypedDict):
    batch: NotRequired[PostRecordsByObjectBulkUpsertStageResponseBatch | None]
    results: NotRequired[list[PostRecordsByObjectBulkUpsertStageResponseResultsItem]]
    summary: NotRequired[dict[str, int]]


class PostRecordsByObjectByIdRestoreResponse(TypedDict):
    already_live: NotRequired[bool]
    record: NotRequired[Record]


class PostSharesBody(TypedDict):
    allow_downloads: NotRequired[object]
    """Optional: false to let visitors view the file but not download it."""
    display_title: NotRequired[object]
    """Optional: the name visitors see instead of the file's own, at most 120 characters, or null for the file's own."""
    expires_at: NotRequired[object]
    """Optional: when the link stops working, an ISO 8601 date and time in the future, or null for no end."""
    file_id: NotRequired[object]
    """Required. The file to share: the file id POST /v1/uploads/{id}/finish answered, or another file of yours stored in this workspace."""
    password: NotRequired[object]
    """Optional: a password visitors must enter, 8 to 128 characters and not a common one, or null for none."""
    require_email: NotRequired[object]
    """Optional: true to ask visitors for their email before the file opens."""
    verify_email: NotRequired[object]
    """Optional: true to prove that email with a one-time code; needs require_email."""
    visit_limit: NotRequired[object]
    """Optional: how many visits the link allows, a whole number from 1 to 1000000, or null for no limit."""
    watermark: NotRequired[object]
    """Optional: true to mark each page with the visitor and the time."""


class PostSharesResponse(TypedDict):
    created: NotRequired[bool]
    """False when an earlier request with the same Idempotency-Key made the link; share is then the link as it is now."""
    share: NotRequired[Share]


PostSharesByIdRevokeResponse: TypeAlias = GetSharesByIdResponse


class PostUploadsBody(TypedDict):
    content_type: NotRequired[object]
    """Required. The file's MIME type, such as application/pdf. The bytes must be that type."""
    filename: NotRequired[object]
    """Required. The file's name, at most 255 characters."""
    size: NotRequired[object]
    """Required. The file's exact size in bytes, at most 52428800."""


class PostUploadsResponseUpload(TypedDict):
    expires_at: NotRequired[str]
    """When put_url stops working."""
    id: NotRequired[str]
    """Pass it to POST /v1/uploads/{id}/finish."""
    max_bytes: NotRequired[int]
    put_url: NotRequired[str]
    """PUT the raw bytes here, once, with the file's Content-Type. Needs no Authorization header; anyone holding the link can use it."""


class PostUploadsResponse(TypedDict):
    upload: NotRequired[PostUploadsResponseUpload]


class PostUploadsByIdFinishResponseFile(TypedDict):
    id: NotRequired[str]
    """The file id."""
    mime_type: NotRequired[str | None]
    name: NotRequired[str | None]
    size: NotRequired[int | None]
    """Bytes."""


class PostUploadsByIdFinishResponse(TypedDict):
    file: NotRequired[PostUploadsByIdFinishResponseFile]
