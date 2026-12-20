# Generated from the Pantheon API's OpenAPI spec. Do not edit.

"""Pantheon as an OAuth server: who signs people in, which API the tokens are for, and what an app can ask for."""

from __future__ import annotations

from typing import Literal, TypeAlias

ISSUER = "https://auth.pantheon.run"
RESOURCE = "https://api.pantheon.run/v1"
OAuthScope: TypeAlias = Literal["deals:read", "deals:write", "contacts:read", "contacts:write", "read", "send"]
SCOPES: tuple[OAuthScope, ...] = ("deals:read", "deals:write", "contacts:read", "contacts:write", "read", "send")
