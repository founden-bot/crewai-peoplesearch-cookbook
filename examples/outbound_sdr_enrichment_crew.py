"""CrewAI Outbound SDR Crew powered by PeopleSearch.im live verified work emails & 24/7 domain intel.

Prepaid credit packs ($19 Starter / $50 Scale / $150 Agency / $299 Enterprise Bulk):
https://peoplesearch.im/pricing
"""
import os
import requests
from crewai.tools import tool

API_BASE = "https://peoplesearch.im/api/v1"


@tool("Find Decision Makers With Verified Emails")
def find_verified_contacts(query: str, count: int = 3) -> dict:
    """Deliver matching B2B profiles and live-verified work emails (unfound emails refunded automatically)."""
    res = requests.post(
        f"{API_BASE}/deliver",
        json={"query": query, "count": count, "withEmail": True},
        headers={"Authorization": f"Bearer {os.environ['PEOPLESEARCH_API_KEY']}"},
        timeout=45,
    )
    res.raise_for_status()
    return res.json()
