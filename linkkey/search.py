"""Search operations — people, companies, posts, jobs, URL, lookup, find."""

from __future__ import annotations

from typing import Any, Iterator

from ._resource import Resource


class SearchResource(Resource):
    """``client.search.*``"""

    # -- people ---------------------------------------------------------------

    def people(
        self,
        *,
        query: str | None = None,
        cursor: str | None = None,
        limit: int | None = None,
        company: str | None = None,
        title: str | None = None,
        location: str | None = None,
        industry: str | None = None,
        school: str | None = None,
        connection_degree: str | None = None,
    ) -> dict[str, Any]:
        """Search for people on LinkedIn.

        GET /v1/search/people
        """
        return self._get(
            "/v1/search/people",
            query=query,
            cursor=cursor,
            limit=limit,
            company=company,
            title=title,
            location=location,
            industry=industry,
            school=school,
            connection_degree=connection_degree,
        )

    def people_iter(self, *, limit: int = 100, **params: Any) -> Iterator[dict[str, Any]]:
        """Auto-paginate through people search results."""
        return self._paginate("/v1/search/people", limit=limit, **params)

    # -- companies ------------------------------------------------------------

    def companies(
        self,
        *,
        query: str | None = None,
        cursor: str | None = None,
        limit: int | None = None,
        industry: str | None = None,
        size: str | None = None,
    ) -> dict[str, Any]:
        """Search for companies.

        GET /v1/search/companies
        """
        return self._get(
            "/v1/search/companies",
            query=query,
            cursor=cursor,
            limit=limit,
            industry=industry,
            size=size,
        )

    def companies_iter(self, *, limit: int = 100, **params: Any) -> Iterator[dict[str, Any]]:
        """Auto-paginate through company search results."""
        return self._paginate("/v1/search/companies", limit=limit, **params)

    # -- posts ----------------------------------------------------------------

    def posts(
        self,
        *,
        query: str | None = None,
        cursor: str | None = None,
        limit: int | None = None,
        author: str | None = None,
        sort: str | None = None,
    ) -> dict[str, Any]:
        """Search for posts.

        GET /v1/search/posts
        """
        return self._get(
            "/v1/search/posts",
            query=query,
            cursor=cursor,
            limit=limit,
            author=author,
            sort=sort,
        )

    def posts_iter(self, *, limit: int = 100, **params: Any) -> Iterator[dict[str, Any]]:
        """Auto-paginate through post search results."""
        return self._paginate("/v1/search/posts", limit=limit, **params)

    # -- jobs -----------------------------------------------------------------

    def jobs(
        self,
        *,
        query: str | None = None,
        cursor: str | None = None,
        limit: int | None = None,
        location: str | None = None,
        company: str | None = None,
        remote: bool | None = None,
        experience_level: str | None = None,
    ) -> dict[str, Any]:
        """Search for job listings.

        GET /v1/search/jobs
        """
        return self._get(
            "/v1/search/jobs",
            query=query,
            cursor=cursor,
            limit=limit,
            location=location,
            company=company,
            remote=remote,
            experience_level=experience_level,
        )

    def jobs_iter(self, *, limit: int = 100, **params: Any) -> Iterator[dict[str, Any]]:
        """Auto-paginate through job search results."""
        return self._paginate("/v1/search/jobs", limit=limit, **params)

    def get_job(self, job: str) -> dict[str, Any]:
        """Get a single job by ID.

        GET /v1/jobs/{job}
        """
        return self._get(f"/v1/jobs/{job}")

    # -- URL lookup -----------------------------------------------------------

    def by_url(self, *, url: str) -> dict[str, Any]:
        """Look up a profile or company by LinkedIn URL.

        GET /v1/search/url
        """
        return self._get("/v1/search/url", url=url)

    # -- people at company ----------------------------------------------------

    def people_at_company(
        self,
        *,
        company: str,
        cursor: str | None = None,
        limit: int | None = None,
        title: str | None = None,
    ) -> dict[str, Any]:
        """List people at a company.

        GET /v1/companies/people
        """
        return self._get(
            "/v1/companies/people",
            company=company,
            cursor=cursor,
            limit=limit,
            title=title,
        )

    def people_at_company_iter(
        self, *, company: str, limit: int = 100, **params: Any
    ) -> Iterator[dict[str, Any]]:
        """Auto-paginate through people at a company."""
        return self._paginate("/v1/companies/people", company=company, limit=limit, **params)

    # -- lookup ---------------------------------------------------------------

    def lookup(
        self,
        *,
        email: str | None = None,
        phone: str | None = None,
        linkedin_url: str | None = None,
        name: str | None = None,
        company: str | None = None,
    ) -> dict[str, Any]:
        """Reverse-lookup a person by email, phone, URL or name+company.

        GET /v1/lookup
        """
        return self._get(
            "/v1/lookup",
            email=email,
            phone=phone,
            linkedin_url=linkedin_url,
            name=name,
            company=company,
        )

    # -- find (POST endpoints) ------------------------------------------------

    def find_people(self, **body: Any) -> dict[str, Any]:
        """Find people matching criteria (advanced).

        POST /v1/find/people
        """
        return self._post("/v1/find/people", **body)

    def find_hiring_team(self, **body: Any) -> dict[str, Any]:
        """Find the hiring team for a role or company.

        POST /v1/find/hiring-team
        """
        return self._post("/v1/find/hiring-team", **body)

    def find_posts(self, **body: Any) -> dict[str, Any]:
        """Find posts matching criteria.

        POST /v1/find/posts
        """
        return self._post("/v1/find/posts", **body)
