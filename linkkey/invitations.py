"""Invitation operations — send, accept, ignore, withdraw, list."""

from __future__ import annotations

from typing import Any, Iterator

from ._resource import Resource


class InvitationsResource(Resource):
    """``client.invitations.*``"""

    def send(
        self,
        *,
        to: str,
        message: str | None = None,
    ) -> dict[str, Any]:
        """Send a connection invitation.

        POST /v1/invitations
        """
        body: dict[str, Any] = {"to": to}
        if message is not None:
            body["message"] = message
        return self._post("/v1/invitations", **body)

    def list(
        self,
        *,
        direction: str | None = None,
        cursor: str | None = None,
        limit: int | None = None,
    ) -> dict[str, Any]:
        """List pending invitations.

        GET /v1/invitations
        """
        return self._get(
            "/v1/invitations",
            direction=direction,
            cursor=cursor,
            limit=limit,
        )

    def list_iter(self, *, limit: int = 100, **params: Any) -> Iterator[dict[str, Any]]:
        """Auto-paginate through invitations."""
        return self._paginate("/v1/invitations", limit=limit, **params)

    def accept(self, *, id: str) -> dict[str, Any]:
        """Accept a received invitation.

        POST /v1/invitations/accept
        """
        return self._post("/v1/invitations/accept", id=id)

    def ignore(self, *, id: str) -> dict[str, Any]:
        """Ignore a received invitation.

        POST /v1/invitations/ignore
        """
        return self._post("/v1/invitations/ignore", id=id)

    def withdraw(self, *, id: str) -> dict[str, Any]:
        """Withdraw a sent invitation.

        POST /v1/invitations/withdraw
        """
        return self._post("/v1/invitations/withdraw", id=id)
