"""Messaging operations — conversations, messages, InMail."""

from __future__ import annotations

from typing import Any, Iterator

from ._resource import Resource


class MessagingResource(Resource):
    """``client.messaging.*``"""

    # -- conversations --------------------------------------------------------

    def conversations(
        self,
        *,
        cursor: str | None = None,
        limit: int | None = None,
    ) -> dict[str, Any]:
        """List conversations.

        GET /v1/conversations
        """
        return self._get("/v1/conversations", cursor=cursor, limit=limit)

    def conversations_iter(self, *, limit: int = 100) -> Iterator[dict[str, Any]]:
        """Auto-paginate through conversations."""
        return self._paginate("/v1/conversations", limit=limit)

    def get_conversation(
        self,
        *,
        id: str,
        cursor: str | None = None,
        limit: int | None = None,
    ) -> dict[str, Any]:
        """Get messages in a conversation.

        GET /v1/conversations/messages
        """
        return self._get(
            "/v1/conversations/messages",
            id=id,
            cursor=cursor,
            limit=limit,
        )

    def messages_iter(self, *, id: str, limit: int = 100) -> Iterator[dict[str, Any]]:
        """Auto-paginate through messages in a conversation."""
        return self._paginate("/v1/conversations/messages", id=id, limit=limit)

    def mark_read(self, *, id: str) -> dict[str, Any]:
        """Mark a conversation as read.

        POST /v1/conversations/read
        """
        return self._post("/v1/conversations/read", id=id)

    # -- sending --------------------------------------------------------------

    def send(
        self,
        *,
        to: str,
        text: str,
        subject: str | None = None,
        inmail: bool | None = None,
    ) -> dict[str, Any]:
        """Send a new message to someone.

        POST /v1/messages
        """
        body: dict[str, Any] = {"to": to, "text": text}
        if subject is not None:
            body["subject"] = subject
        if inmail is not None:
            body["inmail"] = inmail
        return self._post("/v1/messages", **body)

    def reply(
        self,
        *,
        id: str,
        text: str,
    ) -> dict[str, Any]:
        """Reply in an existing conversation thread.

        POST /v1/conversations/reply
        """
        return self._post("/v1/conversations/reply", id=id, text=text)

    # -- reactions & editing --------------------------------------------------

    def react(self, *, id: str, type: str = "like") -> dict[str, Any]:
        """React to a message.

        POST /v1/messages/react
        """
        return self._post("/v1/messages/react", id=id, type=type)

    def edit(self, *, id: str, text: str) -> dict[str, Any]:
        """Edit a sent message.

        POST /v1/messages/edit
        """
        return self._post("/v1/messages/edit", id=id, text=text)

    def delete(self, *, id: str) -> dict[str, Any]:
        """Delete a message.

        POST /v1/messages/delete
        """
        return self._post("/v1/messages/delete", id=id)

    # -- InMail ---------------------------------------------------------------

    def inmail_balance(self) -> dict[str, Any]:
        """Check remaining InMail credits.

        GET /v1/messages/inmail-balance
        """
        return self._get("/v1/messages/inmail-balance")
