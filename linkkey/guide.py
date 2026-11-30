"""Guide and raw LinkedIn operations."""

from __future__ import annotations

from typing import Any

from ._resource import Resource


class GuideResource(Resource):
    """``client.guide.*``"""

    def how_to(self, *, query: str) -> dict[str, Any]:
        """Ask the API how to accomplish something.

        GET /v1/how-to
        """
        return self._get("/v1/how-to", query=query)

    def raw_request(self, **body: Any) -> dict[str, Any]:
        """Execute a raw LinkedIn API request through the proxy.

        POST /v1/linkedin/raw
        """
        return self._post("/v1/linkedin/raw", **body)

    def interface_status(self) -> dict[str, Any]:
        """Check the status of LinkedIn interfaces.

        GET /v1/linkedin/interfaces
        """
        return self._get("/v1/linkedin/interfaces")
