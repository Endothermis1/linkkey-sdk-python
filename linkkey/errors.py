"""Linkkey error hierarchy.

Every API error is a LinkkeyError with a machine-readable ``type`` and an HTTP
``status``.  Subclasses let callers catch narrow categories::

    try:
        client.send_message(to="someone", text="hi")
    except RateLimitError as e:
        time.sleep(e.retry_after or 5)
    except LinkkeyError as e:
        print(e.type, e.message)
"""

from __future__ import annotations

from typing import Any, Optional


class LinkkeyError(Exception):
    """Base for every error the SDK raises."""

    def __init__(
        self,
        message: str = "",
        *,
        type: str = "error",
        status: int = 0,
        request_id: Optional[str] = None,
        details: Any = None,
        retry_after: Optional[float] = None,
    ) -> None:
        super().__init__(message)
        self.type = type
        self.message = message
        self.status = status
        self.request_id = request_id
        self.details = details
        self.retry_after = retry_after

    def __repr__(self) -> str:
        parts = [f"type={self.type!r}"]
        if self.status:
            parts.append(f"status={self.status}")
        if self.request_id:
            parts.append(f"request_id={self.request_id!r}")
        return f"{self.__class__.__name__}({', '.join(parts)}, {self.message!r})"


class InvalidRequestError(LinkkeyError):
    """The request was malformed or missing a required parameter."""


class AuthenticationError(LinkkeyError):
    """The API key is missing, invalid or revoked."""


class PermissionError(LinkkeyError):
    """The key does not have the scope this call needs."""


class NotFoundError(LinkkeyError):
    """The resource does not exist."""


class RateLimitError(LinkkeyError):
    """Too many requests.  ``retry_after`` says how many seconds to wait."""


class BudgetExhaustedError(LinkkeyError):
    """A daily LinkedIn budget is used up.  Wait for the next day."""


class ConnectionError(LinkkeyError):
    """Could not reach the API server."""


class TimeoutError(LinkkeyError):
    """The request (or a job) timed out."""


_STATUS_MAP: dict[int, type[LinkkeyError]] = {
    400: InvalidRequestError,
    401: AuthenticationError,
    403: PermissionError,
    404: NotFoundError,
    422: InvalidRequestError,
}


def _error_from_response(
    status: int, body: Any, headers: dict[str, str] | None = None
) -> LinkkeyError:
    """Build the right error subclass from an HTTP response."""
    headers = headers or {}
    err_obj = {}
    request_id: str | None = None
    if isinstance(body, dict):
        err_obj = body.get("error", body)
        request_id = body.get("request_id") or headers.get("x-request-id")

    err_type = err_obj.get("type", "api_error") if isinstance(err_obj, dict) else "api_error"
    err_msg = err_obj.get("message", str(body)) if isinstance(err_obj, dict) else str(body)

    retry_after: float | None = None
    if "retry-after" in headers:
        try:
            retry_after = float(headers["retry-after"])
        except (ValueError, TypeError):
            pass

    if status == 429:
        if err_type == "budget_exhausted":
            cls = BudgetExhaustedError
        else:
            cls = RateLimitError
    else:
        cls = _STATUS_MAP.get(status, LinkkeyError)

    return cls(
        err_msg,
        type=err_type,
        status=status,
        request_id=request_id,
        details=err_obj if isinstance(err_obj, dict) else None,
        retry_after=retry_after,
    )
