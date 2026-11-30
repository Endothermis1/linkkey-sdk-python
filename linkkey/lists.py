"""List operations — save, remove, get lists."""

from __future__ import annotations

from typing import Any, Iterator

from ._resource import Resource


class ListsResource(Resource):
    """``client.lists.*``"""

    def get_all(
        self,
        *,
        cursor: str | None = None,
        limit: int | None = None,
    ) -> dict[str, Any]:
        """Get all lists.

        GET /v1/lists
        """
        return self._get("/v1/lists", cursor=cursor, limit=limit)

    def get_all_iter(self, *, limit: int = 100) -> Iterator[dict[str, Any]]:
        """Auto-paginate through lists."""
        return self._paginate("/v1/lists", limit=limit)

    def save(
        self,
        *,
        list_id: str,
        members: list[str],
    ) -> dict[str, Any]:
        """Add members to a list.

        POST /v1/lists/members
        """
        return self._post("/v1/lists/members", list_id=list_id, members=members)

    def remove(
        self,
        *,
        list_id: str,
        members: list[str],
    ) -> dict[str, Any]:
        """Remove members from a list.

        POST /v1/lists/remove
        """
        return self._post("/v1/lists/remove", list_id=list_id, members=members)
