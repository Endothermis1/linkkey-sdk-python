"""Base class for resource namespaces."""

from __future__ import annotations

from typing import TYPE_CHECKING, Any, Iterator

if TYPE_CHECKING:
    from .client import Client


class Resource:
    """Thin wrapper that holds a back-reference to the client."""

    def __init__(self, client: Client) -> None:
        self._client = client

    def _get(self, path: str, **params: Any) -> Any:
        return self._client.get(path, **params)

    def _post(self, path: str, *, params: dict[str, Any] | None = None, **body: Any) -> Any:
        return self._client.post(path, params=params, **body)

    def _delete(self, path: str, **params: Any) -> Any:
        return self._client.delete(path, **params)

    def _paginate(self, path: str, *, data_key: str = "data", limit: int = 100, **params: Any) -> Iterator[Any]:
        return self._client.paginate(path, data_key=data_key, limit=limit, **params)
