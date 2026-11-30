"""Profile and company operations."""

from __future__ import annotations

from typing import Any, Iterator

from ._resource import Resource


class ProfilesResource(Resource):
    """``client.profiles.*``"""

    def get(self, person: str) -> dict[str, Any]:
        """Get a full profile by ID or vanity name.

        GET /v1/profiles/{person}
        """
        return self._get(f"/v1/profiles/{person}")

    def me(self) -> dict[str, Any]:
        """Get the authenticated user's own profile.

        GET /v1/me/profile
        """
        return self._get("/v1/me/profile")

    def contact(self, person: str) -> dict[str, Any]:
        """Get contact info for a person.

        GET /v1/profiles/{person}/contact
        """
        return self._get(f"/v1/profiles/{person}/contact")

    def relationship(self, person: str) -> dict[str, Any]:
        """Get relationship details with a person (connection degree, shared connections, etc).

        GET /v1/profiles/{person}/relationship
        """
        return self._get(f"/v1/profiles/{person}/relationship")

    def company(self, company: str) -> dict[str, Any]:
        """Get a company profile.

        GET /v1/companies/{company}
        """
        return self._get(f"/v1/companies/{company}")

    def find_email(
        self,
        *,
        id: str | None = None,
        linkedin_url: str | None = None,
        name: str | None = None,
        company: str | None = None,
    ) -> dict[str, Any]:
        """Find a person's email address.

        GET /v1/email/find
        """
        return self._get(
            "/v1/email/find",
            id=id,
            linkedin_url=linkedin_url,
            name=name,
            company=company,
        )

    def viewers(
        self,
        *,
        cursor: str | None = None,
        limit: int | None = None,
    ) -> dict[str, Any]:
        """List people who viewed your profile.

        GET /v1/me/viewers
        """
        return self._get("/v1/me/viewers", cursor=cursor, limit=limit)

    def viewers_iter(self, *, limit: int = 100) -> Iterator[dict[str, Any]]:
        """Auto-paginate through profile viewers."""
        return self._paginate("/v1/me/viewers", limit=limit)

    def notifications(
        self,
        *,
        cursor: str | None = None,
        limit: int | None = None,
    ) -> dict[str, Any]:
        """List notifications.

        GET /v1/notifications
        """
        return self._get("/v1/notifications", cursor=cursor, limit=limit)

    def notifications_iter(self, *, limit: int = 100) -> Iterator[dict[str, Any]]:
        """Auto-paginate through notifications."""
        return self._paginate("/v1/notifications", limit=limit)
