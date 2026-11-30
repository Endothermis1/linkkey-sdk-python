"""Linkkey Python SDK — full-featured client for the Linkkey LinkedIn API."""

from .client import Client
from .errors import (
    AuthenticationError,
    BudgetExhaustedError,
    ConnectionError,
    InvalidRequestError,
    LinkkeyError,
    NotFoundError,
    PermissionError,
    RateLimitError,
    TimeoutError,
)
from .version import __version__

__all__ = [
    "Client",
    "__version__",
    # errors
    "LinkkeyError",
    "InvalidRequestError",
    "AuthenticationError",
    "PermissionError",
    "NotFoundError",
    "RateLimitError",
    "BudgetExhaustedError",
    "ConnectionError",
    "TimeoutError",
]
