"""CrewAI B2B Account Research Crew powered by PeopleSearch.im prepaid API credits.

Runs 24/7 zero-provider domain intelligence (/api/v1/tools/company-intel) plus optional
decision-maker lookup (/api/v1/deliver) using a single PEOPLESEARCH_API_KEY.

Setup:
  pip install crewai requests
  export PEOPLESEARCH_API_KEY="sk_sift_..."  # Prepaid packs ($19-$299, valid for 12 months): https://peoplesearch.im/pricing
"""
import os
import requests
from crewai.tools import tool

API_BASE = "https://peoplesearch.im/api/v1"


@tool("PeopleSearch Company Intel")
def company_intel_tool(domain: str) -> dict:
    """Return live website contacts, tech stack, MX/SPF/DMARC, WHOIS age, and open ATS jobs for a domain (1 credit)."""
    res = requests.get(
        f"{API_BASE}/tools/company-intel",
        params={"domain": domain},
        headers={"Authorization": f"Bearer {os.environ["PEOPLESEARCH_API_KEY"]}"},
        timeout=30,
    )
    res.raise_for_status()
    return res.json()


@tool("PeopleSearch Tech Stack")
def tech_stack_tool(domain: str) -> dict:
    """Detect 270+ CMS, CRM, analytics, payment, and cloud technologies on a company website (1 credit)."""
    res = requests.get(
        f"{API_BASE}/tools/tech-stack",
        params={"domain": domain},
        headers={"Authorization": f"Bearer {os.environ["PEOPLESEARCH_API_KEY"]}"},
        timeout=30,
    )
    res.raise_for_status()
    return res.json()
