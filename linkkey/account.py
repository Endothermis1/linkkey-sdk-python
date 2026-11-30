"""Account operations — connection status, sync, health, usage, events, jobs."""

from __future__ import annotations

from typing import Any, Iterator

from ._resource import Resource


class AccountResource(Resource):
    """``client.account.*``"""

    def get(self) -> dict[str, Any]:
        """Get the linked account info.

        GET /v1/account
        """
        return self._get("/v1/account")

    def disconnect(self) -> dict[str, Any]:
        """Disconnect the linked account.

        DELETE /v1/account
        """
        return self._delete("/v1/account")

    def sync(self) -> dict[str, Any]:
        """Trigger a network sync.

        POST /v1/account/sync
        """
        return self._post("/v1/account/sync")

    def health(self) -> dict[str, Any]:
        """Run a health check on the linked account.

        POST /v1/account/health
        """
        return self._post("/v1/account/health")

    def usage(self) -> dict[str, Any]:
        """Get API usage statistics.

        GET /v1/usage
        """
        return self._get("/v1/usage")

    def events(
        self,
        *,
        cursor: str | None = None,
        limit: int | None = None,
        type: str | None = None,
    ) -> dict[str, Any]:
        """List account events.

        GET /v1/events
        """
        params: dict[str, Any] = {}
        if cursor is not None:
            params["cursor"] = cursor
        if limit is not None:
            params["limit"] = limit
        if type is not None:
            params["type"] = type
        return self._get("/v1/events", **params)

    def events_iter(
        self,
        *,
        type: str | None = None,
        limit: int = 100,
    ) -> Iterator[dict[str, Any]]:
        """Auto-paginate through events."""
        params: dict[str, Any] = {}
        if type is not None:
            params["type"] = type
        return self._paginate("/v1/events", limit=limit, **params)

    def create_connect_link(self) -> dict[str, Any]:
        """Create an OAuth connect link for a new account.

        POST /v1/connect/link
        """
        return self._post("/v1/connect/link")

    def job_status(self, *, id: str) -> dict[str, Any]:
        """Check a background job's status.

        GET /v1/jobs/status
        """
        return self._get("/v1/jobs/status", id=id)

    def wait_for_job(
        self,
        job_id: str,
        *,
        poll_interval: float = 2.0,
        timeout: float = 300.0,
    ) -> dict[str, Any]:
        """Poll a job until it completes. Convenience wrapper."""
        return self._client.wait_for_job(
            job_id, poll_interval=poll_interval, timeout=timeout
        )
