"""CrewAI BaseTool wrappers for PeopleSearch.im REST API."""

from __future__ import annotations

import json
import os
import urllib.request
from typing import Any, Dict, Optional, Type

try:
    from crewai.tools import BaseTool
except ImportError:  # Allows offline unit testing without heavy CrewAI runtime installed
    class BaseTool:  # type: ignore
        name: str = ""
        description: str = ""

        def __init__(self, **kwargs: Any) -> None:
            for k, v in kwargs.items():
                setattr(self, k, v)

        def run(self, *args: Any, **kwargs: Any) -> str:
            return self._run(*args, **kwargs)


def _ps_request(method: str, path: str, body: Optional[Dict[str, Any]] = None, api_key: Optional[str] = None) -> Dict[str, Any]:
    key = (api_key if api_key is not None else os.environ.get("PEOPLESEARCH_API_KEY", "")).strip()
    headers = {"Accept": "application/json", "User-Agent": "crewai-peoplesearch-cookbook/1.0"}
    if key:
        headers["Authorization"] = f"Bearer {key}"
    data = None
    if body is not None:
        headers["Content-Type"] = "application/json"
        data = json.dumps(body).encode("utf-8")
    req = urllib.request.Request(f"https://peoplesearch.im{path}", data=data, headers=headers, method=method)
    with urllib.request.urlopen(req, timeout=30) as resp:
        return json.loads(resp.read().decode("utf-8"))


class PeopleSearchPreviewTool(BaseTool):
    name: str = "peoplesearch_preview"
    description: str = "Free plain-English B2B people search returning total matches and masked previews."

    def _run(self, query: str, limit: int = 5) -> str:
        return json.dumps(_ps_request("POST", "/api/v1/search", {"entity": "people", "query": query, "limit": limit}))


class PeopleDeliverTool(BaseTool):
    name: str = "peoplesearch_deliver"
    description: str = "Unlock full B2B profiles and live SMTP-verified work emails for a plain-English query (1 cr/profile + 1 cr/email found)."

    def _run(self, query: str, count: int = 5, with_email: bool = True) -> str:
        return json.dumps(_ps_request("POST", "/api/v1/deliver", {"query": query, "count": count, "withEmail": with_email}))


class WorkEmailFinderTool(BaseTool):
    name: str = "peoplesearch_find_work_email"
    description: str = "Find a verified work email from first name, last name, and company or domain."

    def _run(self, firstname: str, lastname: str, company_or_domain: str) -> str:
        return json.dumps(
            _ps_request(
                "POST",
                "/api/v1/tools",
                {"tool": "work-email-finder", "input": {"firstname": firstname, "lastname": lastname, "companyOrDomain": company_or_domain}},
            )
        )


class EmailVerifierTool(BaseTool):
    name: str = "peoplesearch_verify_email"
    description: str = "Live SMTP mailbox verification (deliverable, undeliverable, risky, unknown) without sending email."

    def _run(self, email: str) -> str:
        return json.dumps(_ps_request("POST", "/api/v1/tools", {"tool": "email-verifier", "input": {"email": email}}))


class ReverseEmailLookupTool(BaseTool):
    name: str = "peoplesearch_reverse_email"
    description: str = "Resolve an inbound work email into full name, role, company, and LinkedIn profile URL."

    def _run(self, email: str) -> str:
        return json.dumps(_ps_request("POST", "/api/v1/tools", {"tool": "reverse-email-lookup", "input": {"email": email}}))


class LinkedInProfileLookupTool(BaseTool):
    name: str = "peoplesearch_linkedin_profile"
    description: str = "Enrich a LinkedIn /in/ profile URL into structured role, company, and career history."

    def _run(self, url: str) -> str:
        return json.dumps(_ps_request("POST", "/api/v1/tools", {"tool": "linkedin-profile-lookup", "input": {"url": url}}))


class CompanyLookupTool(BaseTool):
    name: str = "peoplesearch_company_lookup"
    description: str = "Enrich a LinkedIn /company/ URL into headcount, industry, headquarters, and website."

    def _run(self, url: str) -> str:
        return json.dumps(_ps_request("POST", "/api/v1/tools", {"tool": "company-lookup", "input": {"url": url}}))


def all_peoplesearch_tools():
    return [
        PeopleSearchPreviewTool(),
        PeopleDeliverTool(),
        WorkEmailFinderTool(),
        EmailVerifierTool(),
        ReverseEmailLookupTool(),
        LinkedInProfileLookupTool(),
        CompanyLookupTool(),
    ]
