"""Outbox operations — queue, list, cancel, pause scheduled actions."""

from __future__ import annotations

from typing import Any, Iterator

from ._resource import Resource


class OutboxResource(Resource):
    """``client.outbox.*``"""

    def queue(self, *, actions: list[dict[str, Any]]) -> dict[str, Any]:
        """Queue one or more actions for execution.

        POST /v1/outbox
        """
        return self._post("/v1/outbox", actions=actions)

    def list(
        self,
        *,
        status: str | None = None,
        cursor: str | None = None,
        limit: int | None = None,
    ) -> dict[str, Any]:
        """List queued outbox actions.

        GET /v1/outbox
        """
        return self._get(
            "/v1/outbox",
            status=status,
            cursor=cursor,
            limit=limit,
        )

    def list_iter(self, *, limit: int = 100, **params: Any) -> Iterator[dict[str, Any]]:
        """Auto-paginate through outbox items."""
        return self._paginate("/v1/outbox", limit=limit, **params)

    def cancel(self, *, ids: list[str]) -> dict[str, Any]:
        """Cancel queued actions.

        POST /v1/outbox/cancel
        """
        return self._post("/v1/outbox/cancel", ids=ids)

    def pause(self, *, paused: bool = True) -> dict[str, Any]:
        """Pause or resume the outbox.

        POST /v1/outbox/pause
        """
        return self._post("/v1/outbox/pause", paused=paused)

    def check_sent(
        self,
        *,
        type: str | None = None,
        to: str | None = None,
    ) -> dict[str, Any]:
        """Check if an action was already sent.

        GET /v1/writes/check
        """
        return self._get("/v1/writes/check", type=type, to=to)
