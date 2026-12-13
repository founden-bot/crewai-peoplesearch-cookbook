"""Multi-agent CrewAI Executive & Engineering Recruiting Crew."""

from __future__ import annotations

from tools.peoplesearch_tools import LinkedInProfileLookupTool, PeopleDeliverTool, PeopleSearchPreviewTool


def build_recruiting_crew(role_query: str = "Staff Distributed Systems Engineers at fintech companies in London"):
    from crewai import Agent, Crew, Process, Task

    sourcer = Agent(
        role="Technical Sourcer",
        goal="Find high-signal passive candidates with verified work emails",
        backstory="Executive technical recruiter focused on precision role and domain fit.",
        tools=[PeopleSearchPreviewTool(), PeopleDeliverTool(), LinkedInProfileLookupTool()],
        verbose=True,
    )
    t1 = Task(
        description=f"Preview matches for '{role_query}', then deliver 5 profiles with verified emails.",
        expected_output="Shortlist of 5 verified candidates with role summary and LinkedIn URL.",
        agent=sourcer,
    )
    return Crew(agents=[sourcer], tasks=[t1], process=Process.sequential)
