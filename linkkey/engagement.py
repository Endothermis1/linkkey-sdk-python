"""Engagement operations — follow, visit, endorse."""

from __future__ import annotations

from typing import Any

from ._resource import Resource


class EngagementResource(Resource):
    """``client.engagement.*``"""

    def follow(self, *, id: str) -> dict[str, Any]:
        """Follow a person or company.

        POST /v1/follow
        """
        return self._post("/v1/follow", id=id)

    def visit(self, *, id: str) -> dict[str, Any]:
        """Visit a profile (registers a profile view).

        POST /v1/profiles/visit
        """
        return self._post("/v1/profiles/visit", id=id)

    def endorse(self, *, id: str, skill: str) -> dict[str, Any]:
        """Endorse someone for a skill.

        POST /v1/profiles/endorse
        """
        return self._post("/v1/profiles/endorse", id=id, skill=skill)
