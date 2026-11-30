"""Post operations — CRUD, comments, reactions."""

from __future__ import annotations

from typing import Any, Iterator

from ._resource import Resource


class PostsResource(Resource):
    """``client.posts.*``"""

    def list(
        self,
        *,
        author: str | None = None,
        cursor: str | None = None,
        limit: int | None = None,
        sort: str | None = None,
    ) -> dict[str, Any]:
        """List posts.

        GET /v1/posts
        """
        return self._get(
            "/v1/posts",
            author=author,
            cursor=cursor,
            limit=limit,
            sort=sort,
        )

    def list_iter(self, *, limit: int = 100, **params: Any) -> Iterator[dict[str, Any]]:
        """Auto-paginate through posts."""
        return self._paginate("/v1/posts", limit=limit, **params)

    def create(self, *, text: str, **kwargs: Any) -> dict[str, Any]:
        """Create a new post.

        POST /v1/posts
        """
        return self._post("/v1/posts", text=text, **kwargs)

    def get(self, *, id: str) -> dict[str, Any]:
        """Get a single post by ID.

        GET /v1/posts/detail
        """
        return self._get("/v1/posts/detail", id=id)

    # -- comments -------------------------------------------------------------

    def comments(
        self,
        *,
        id: str,
        cursor: str | None = None,
        limit: int | None = None,
    ) -> dict[str, Any]:
        """List comments on a post.

        GET /v1/posts/comments
        """
        return self._get("/v1/posts/comments", id=id, cursor=cursor, limit=limit)

    def comments_iter(self, *, id: str, limit: int = 100) -> Iterator[dict[str, Any]]:
        """Auto-paginate through comments."""
        return self._paginate("/v1/posts/comments", id=id, limit=limit)

    def comment(self, *, id: str, text: str) -> dict[str, Any]:
        """Comment on a post.

        POST /v1/posts/comment
        """
        return self._post("/v1/posts/comment", id=id, text=text)

    def commenters(
        self,
        *,
        id: str,
        cursor: str | None = None,
        limit: int | None = None,
    ) -> dict[str, Any]:
        """List people who commented on a post.

        GET /v1/posts/commenters
        """
        return self._get("/v1/posts/commenters", id=id, cursor=cursor, limit=limit)

    def commenters_iter(self, *, id: str, limit: int = 100) -> Iterator[dict[str, Any]]:
        """Auto-paginate through commenters."""
        return self._paginate("/v1/posts/commenters", id=id, limit=limit)

    # -- reactions ------------------------------------------------------------

    def reactions(
        self,
        *,
        id: str,
        cursor: str | None = None,
        limit: int | None = None,
    ) -> dict[str, Any]:
        """List reactions on a post.

        GET /v1/posts/reactions
        """
        return self._get("/v1/posts/reactions", id=id, cursor=cursor, limit=limit)

    def react(self, *, id: str, type: str = "like") -> dict[str, Any]:
        """React to a post.

        POST /v1/posts/react
        """
        return self._post("/v1/posts/react", id=id, type=type)

    def reactors(
        self,
        *,
        id: str,
        cursor: str | None = None,
        limit: int | None = None,
    ) -> dict[str, Any]:
        """List people who reacted to a post.

        GET /v1/posts/reactors
        """
        return self._get("/v1/posts/reactors", id=id, cursor=cursor, limit=limit)

    def reactors_iter(self, *, id: str, limit: int = 100) -> Iterator[dict[str, Any]]:
        """Auto-paginate through reactors."""
        return self._paginate("/v1/posts/reactors", id=id, limit=limit)
