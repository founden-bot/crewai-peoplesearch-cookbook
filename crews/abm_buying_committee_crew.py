"""Multi-agent CrewAI Account-Based Marketing Buying Committee Crew."""

from __future__ import annotations

from tools.peoplesearch_tools import CompanyLookupTool, PeopleDeliverTool, WorkEmailFinderTool


def build_abm_crew(company_domain: str = "linear.app"):
    from crewai import Agent, Crew, Process, Task

    mapper = Agent(
        role="ABM Buying Committee Mapper",
        goal="Identify VP Sales, VP Marketing, and CTO/Founder contacts with verified work emails at target accounts",
        backstory="Enterprise ABM strategist mapping multi-threaded stakeholder outreach.",
        tools=[CompanyLookupTool(), PeopleDeliverTool(), WorkEmailFinderTool()],
        verbose=True,
    )
    t1 = Task(
        description=f"Find VP Sales, Head of Marketing, and CTO/Founder at {company_domain} with verified work emails.",
        expected_output="Structured buying committee table with name, role, verified email, and LinkedIn URL.",
        agent=mapper,
    )
    return Crew(agents=[mapper], tasks=[t1], process=Process.sequential)
