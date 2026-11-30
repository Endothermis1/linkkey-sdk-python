"""Monitor operations — create, list, update, delete, matches."""

from __future__ import annotations

from typing import Any, Iterator

from ._resource import Resource


class MonitorsResource(Resource):
    """``client.monitors.*``"""

    def create(self, **body: Any) -> dict[str, Any]:
        """Create a new monitor.

        POST /v1/monitors
        """
        return self._post("/v1/monitors", **body)

    def list(
        self,
        *,
        cursor: str | None = None,
        limit: int | None = None,
    ) -> dict[str, Any]:
        """List monitors.

        GET /v1/monitors
        """
        return self._get("/v1/monitors", cursor=cursor, limit=limit)

    def list_iter(self, *, limit: int = 100) -> Iterator[dict[str, Any]]:
        """Auto-paginate through monitors."""
        return self._paginate("/v1/monitors", limit=limit)

    def matches(
        self,
        *,
        id: str,
        cursor: str | None = None,
        limit: int | None = None,
    ) -> dict[str, Any]:
        """Get matches for a monitor.

        GET /v1/monitors/matches
        """
        return self._get("/v1/monitors/matches", id=id, cursor=cursor, limit=limit)

    def matches_iter(self, *, id: str, limit: int = 100) -> Iterator[dict[str, Any]]:
        """Auto-paginate through monitor matches."""
        return self._paginate("/v1/monitors/matches", id=id, limit=limit)

    def update(self, *, id: str, **body: Any) -> dict[str, Any]:
        """Update a monitor.

        POST /v1/monitors/update
        """
        return self._post("/v1/monitors/update", id=id, **body)

    def delete(self, *, id: str) -> dict[str, Any]:
        """Delete a monitor.

        POST /v1/monitors/delete
        """
        return self._post("/v1/monitors/delete", id=id)
