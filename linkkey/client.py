"""Core HTTP client with retries, rate-limit back-off, pagination and job polling."""

from __future__ import annotations

import time
import logging
from typing import Any, Iterator, Optional
from urllib.parse import urlencode, urljoin

import httpx

from .errors import (
    LinkkeyError,
    ConnectionError as LinkkeyConnectionError,
    RateLimitError,
    TimeoutError as LinkkeyTimeoutError,
    _error_from_response,
)
from .version import __version__

logger = logging.getLogger("linkkey")

_DEFAULT_BASE = "https://linkkey-api-production.up.railway.app"
_DEFAULT_TIMEOUT = 30.0
_MAX_RETRIES = 3
_RETRY_BACKOFF = [1.0, 2.0, 4.0]
_RETRYABLE = frozenset({408, 429, 500, 502, 503, 504})


class Client:
    """Linkkey API client.

    Parameters
    ----------
    api_key : str
        Bearer token for authentication.
    base_url : str, optional
        Override the API base (default production).
    timeout : float, optional
        Request timeout in seconds (default 30).
    max_retries : int, optional
        How many times to retry transient failures (default 3).
    """

    def __init__(
        self,
        api_key: str,
        *,
        base_url: str = _DEFAULT_BASE,
        timeout: float = _DEFAULT_TIMEOUT,
        max_retries: int = _MAX_RETRIES,
    ) -> None:
        self.api_key = api_key
        self.base_url = base_url.rstrip("/")
        self.timeout = timeout
        self.max_retries = max_retries
        self._http = httpx.Client(
            base_url=self.base_url,
            timeout=timeout,
            headers={
                "Authorization": f"Bearer {api_key}",
                "User-Agent": f"linkkey-python/{__version__}",
                "Accept": "application/json",
            },
        )

        # Lazily-initialised resource namespaces
        self._account: Optional[Any] = None
        self._network: Optional[Any] = None
        self._search: Optional[Any] = None
        self._profiles: Optional[Any] = None
        self._posts: Optional[Any] = None
        self._messaging: Optional[Any] = None
        self._invitations: Optional[Any] = None
        self._outbox: Optional[Any] = None
        self._monitors: Optional[Any] = None
        self._lists: Optional[Any] = None
        self._engagement: Optional[Any] = None
        self._guide: Optional[Any] = None

    # -- resource accessors ---------------------------------------------------

    @property
    def account(self):
        if self._account is None:
            from .account import AccountResource
            self._account = AccountResource(self)
        return self._account

    @property
    def network(self):
        if self._network is None:
            from .network import NetworkResource
            self._network = NetworkResource(self)
        return self._network

    @property
    def search(self):
        if self._search is None:
            from .search import SearchResource
            self._search = SearchResource(self)
        return self._search

    @property
    def profiles(self):
        if self._profiles is None:
            from .profiles import ProfilesResource
            self._profiles = ProfilesResource(self)
        return self._profiles

    @property
    def posts(self):
        if self._posts is None:
            from .posts import PostsResource
            self._posts = PostsResource(self)
        return self._posts

    @property
    def messaging(self):
        if self._messaging is None:
            from .messaging import MessagingResource
            self._messaging = MessagingResource(self)
        return self._messaging

    @property
    def invitations(self):
        if self._invitations is None:
            from .invitations import InvitationsResource
            self._invitations = InvitationsResource(self)
        return self._invitations

    @property
    def outbox(self):
        if self._outbox is None:
            from .outbox import OutboxResource
            self._outbox = OutboxResource(self)
        return self._outbox

    @property
    def monitors(self):
        if self._monitors is None:
            from .monitors import MonitorsResource
            self._monitors = MonitorsResource(self)
        return self._monitors

    @property
    def lists(self):
        if self._lists is None:
            from .lists import ListsResource
            self._lists = ListsResource(self)
        return self._lists

    @property
    def engagement(self):
        if self._engagement is None:
            from .engagement import EngagementResource
            self._engagement = EngagementResource(self)
        return self._engagement

    @property
    def guide(self):
        if self._guide is None:
            from .guide import GuideResource
            self._guide = GuideResource(self)
        return self._guide

    # -- core HTTP layer ------------------------------------------------------

    def request(
        self,
        method: str,
        path: str,
        *,
        params: dict[str, Any] | None = None,
        json: dict[str, Any] | None = None,
    ) -> Any:
        """Execute a request with retries and rate-limit handling."""
        url = path if path.startswith("http") else f"{self.base_url}{path}"

        # Strip None values from params
        if params:
            params = {k: v for k, v in params.items() if v is not None}

        last_exc: Exception | None = None
        for attempt in range(self.max_retries + 1):
            try:
                resp = self._http.request(
                    method,
                    url,
                    params=params,
                    json=json,
                )
            except httpx.ConnectError as exc:
                last_exc = LinkkeyConnectionError(str(exc))
                if attempt < self.max_retries:
                    time.sleep(_RETRY_BACKOFF[min(attempt, len(_RETRY_BACKOFF) - 1)])
                    continue
                raise last_exc from exc
            except httpx.TimeoutException as exc:
                last_exc = LinkkeyTimeoutError(str(exc))
                if attempt < self.max_retries:
                    time.sleep(_RETRY_BACKOFF[min(attempt, len(_RETRY_BACKOFF) - 1)])
                    continue
                raise last_exc from exc

            if resp.status_code < 400:
                ct = resp.headers.get("content-type", "")
                if "application/json" in ct:
                    return resp.json()
                return resp.text

            # Decide whether to retry
            if resp.status_code in _RETRYABLE and attempt < self.max_retries:
                retry_after = None
                if "retry-after" in resp.headers:
                    try:
                        retry_after = float(resp.headers["retry-after"])
                    except (ValueError, TypeError):
                        pass
                wait = retry_after or _RETRY_BACKOFF[min(attempt, len(_RETRY_BACKOFF) - 1)]
                logger.info(
                    "Retrying %s %s (status %d, attempt %d, wait %.1fs)",
                    method, path, resp.status_code, attempt + 1, wait,
                )
                time.sleep(wait)
                continue

            # Non-retryable error
            try:
                body = resp.json()
            except Exception:
                body = resp.text
            raise _error_from_response(
                resp.status_code,
                body,
                dict(resp.headers),
            )

        raise last_exc or LinkkeyError("request failed after retries")

    def get(self, path: str, **params: Any) -> Any:
        return self.request("GET", path, params=params)

    def post(self, path: str, *, params: dict[str, Any] | None = None, **body: Any) -> Any:
        return self.request("POST", path, params=params, json=body or None)

    def delete(self, path: str, **params: Any) -> Any:
        return self.request("DELETE", path, params=params)

    # -- pagination -----------------------------------------------------------

    def paginate(
        self,
        path: str,
        *,
        data_key: str = "data",
        limit: int = 100,
        **params: Any,
    ) -> Iterator[Any]:
        """Auto-paginate through cursor-based endpoints.

        Yields individual items from the ``data_key`` array.  Follows
        ``pagination.next_cursor`` until exhausted.
        """
        params["limit"] = limit
        while True:
            resp = self.get(path, **params)
            items = resp.get(data_key, []) if isinstance(resp, dict) else []
            yield from items

            pag = resp.get("pagination", {}) if isinstance(resp, dict) else {}
            cursor = pag.get("next_cursor")
            if not cursor or not items:
                break
            params["cursor"] = cursor

    # -- job polling ----------------------------------------------------------

    def wait_for_job(
        self,
        job_id: str,
        *,
        poll_interval: float = 2.0,
        timeout: float = 300.0,
    ) -> dict[str, Any]:
        """Poll ``/v1/jobs/status`` until the job completes or times out."""
        deadline = time.monotonic() + timeout
        while True:
            resp = self.get("/v1/jobs/status", id=job_id)
            status = resp.get("status", "")
            if status in ("completed", "done", "finished"):
                return resp
            if status in ("failed", "error"):
                raise LinkkeyError(
                    resp.get("error", "Job failed"),
                    type="job_failed",
                    details=resp,
                )
            if time.monotonic() >= deadline:
                raise LinkkeyTimeoutError(
                    f"Job {job_id} did not complete within {timeout}s"
                )
            time.sleep(poll_interval)

    # -- events ---------------------------------------------------------------

    def stream_events(
        self,
        *,
        cursor: str | None = None,
        poll_interval: float = 2.0,
    ) -> Iterator[dict[str, Any]]:
        """Long-poll ``/v1/events`` and yield each event dict forever."""
        params: dict[str, Any] = {}
        if cursor:
            params["cursor"] = cursor
        while True:
            resp = self.get("/v1/events", **params)
            events = resp.get("data", []) if isinstance(resp, dict) else []
            for ev in events:
                yield ev
            pag = resp.get("pagination", {}) if isinstance(resp, dict) else {}
            next_cursor = pag.get("next_cursor")
            if next_cursor:
                params["cursor"] = next_cursor
            if not events:
                time.sleep(poll_interval)

    # -- lifecycle ------------------------------------------------------------

    def close(self) -> None:
        self._http.close()

    def __enter__(self):
        return self

    def __exit__(self, *exc):
        self.close()
