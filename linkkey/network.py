"""Network operations — connections, map, changes, annotations, tags, import/export."""

from __future__ import annotations

from typing import Any, Iterator

from ._resource import Resource


class NetworkResource(Resource):
    """``client.network.*``"""

    # -- search / list --------------------------------------------------------

    def search(
        self,
        *,
        query: str | None = None,
        cursor: str | None = None,
        limit: int | None = None,
        company: str | None = None,
        title: str | None = None,
        location: str | None = None,
        tag: str | None = None,
        connected_after: str | None = None,
        connected_before: str | None = None,
        sort: str | None = None,
    ) -> dict[str, Any]:
        """Search your network connections.

        GET /v1/network/connections
        """
        return self._get(
            "/v1/network/connections",
            query=query,
            cursor=cursor,
            limit=limit,
            company=company,
            title=title,
            location=location,
            tag=tag,
            connected_after=connected_after,
            connected_before=connected_before,
            sort=sort,
        )

    def search_iter(self, *, limit: int = 100, **params: Any) -> Iterator[dict[str, Any]]:
        """Auto-paginate through network connections."""
        return self._paginate("/v1/network/connections", limit=limit, **params)

    def get(self, *, id: str) -> dict[str, Any]:
        """Get a single connection by ID.

        GET /v1/network/connection
        """
        return self._get("/v1/network/connection", id=id)

    # -- network map ----------------------------------------------------------

    def map(
        self,
        *,
        cursor: str | None = None,
        limit: int | None = None,
    ) -> dict[str, Any]:
        """Get the network map (graph structure).

        GET /v1/network/map
        """
        return self._get("/v1/network/map", cursor=cursor, limit=limit)

    # -- changes --------------------------------------------------------------

    def changes(
        self,
        *,
        cursor: str | None = None,
        limit: int | None = None,
        type: str | None = None,
    ) -> dict[str, Any]:
        """Get recent network changes (new connections, title changes, etc).

        GET /v1/network/changes
        """
        return self._get(
            "/v1/network/changes",
            cursor=cursor,
            limit=limit,
            type=type,
        )

    def changes_iter(self, *, limit: int = 100, **params: Any) -> Iterator[dict[str, Any]]:
        """Auto-paginate through network changes."""
        return self._paginate("/v1/network/changes", limit=limit, **params)

    # -- annotations ----------------------------------------------------------

    def annotate(
        self,
        *,
        id: str,
        notes: str | None = None,
        tags: list[str] | None = None,
    ) -> dict[str, Any]:
        """Annotate a connection with notes or tags.

        POST /v1/network/annotate
        """
        body: dict[str, Any] = {"id": id}
        if notes is not None:
            body["notes"] = notes
        if tags is not None:
            body["tags"] = tags
        return self._post("/v1/network/annotate", **body)

    # -- tags -----------------------------------------------------------------

    def tags(self) -> dict[str, Any]:
        """List all tags in use across the network.

        GET /v1/network/tags
        """
        return self._get("/v1/network/tags")

    # -- export / import ------------------------------------------------------

    def export(self, *, format: str | None = None) -> Any:
        """Export the full network.

        GET /v1/network/export
        """
        return self._get("/v1/network/export", format=format)

    def import_csv(self, *, csv_data: str) -> dict[str, Any]:
        """Import connections from CSV data.

        POST /v1/network/import
        """
        return self._post("/v1/network/import", csv_data=csv_data)

    # -- mutuals & intro paths (also under Search in spec) --------------------

    def mutuals(
        self,
        *,
        id: str,
        cursor: str | None = None,
        limit: int | None = None,
    ) -> dict[str, Any]:
        """Find mutual connections with someone.

        GET /v1/network/mutuals
        """
        return self._get("/v1/network/mutuals", id=id, cursor=cursor, limit=limit)

    def mutuals_iter(self, *, id: str, limit: int = 100) -> Iterator[dict[str, Any]]:
        """Auto-paginate through mutual connections."""
        return self._paginate("/v1/network/mutuals", id=id, limit=limit)

    def intro_paths(
        self,
        *,
        id: str,
        cursor: str | None = None,
        limit: int | None = None,
    ) -> dict[str, Any]:
        """Find introduction paths to someone.

        GET /v1/network/intro-paths
        """
        return self._get("/v1/network/intro-paths", id=id, cursor=cursor, limit=limit)

    def remove(self, *, id: str) -> dict[str, Any]:
        """Remove a connection from your network.

        POST /v1/network/remove
        """
        return self._post("/v1/network/remove", id=id)
