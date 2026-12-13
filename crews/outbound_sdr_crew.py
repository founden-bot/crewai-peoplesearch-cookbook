"""Multi-agent CrewAI Outbound SDR Prospecting Crew."""

from __future__ import annotations

from tools.peoplesearch_tools import EmailVerifierTool, PeopleDeliverTool, PeopleSearchPreviewTool


def build_outbound_sdr_crew(icp_query: str = "Heads of Revenue Operations at Series B SaaS companies in the US"):
    from crewai import Agent, Crew, Process, Task

    researcher = Agent(
        role="ICP Audience Researcher",
        goal="Validate total addressable buyer count using free PeopleSearch.im preview searches before spending credits",
        backstory="Disciplined B2B RevOps analyst who narrows filters until the preview matches the exact ICP.",
        tools=[PeopleSearchPreviewTool()],
        verbose=True,
    )
    enricher = Agent(
        role="Verified Contact Enricher",
        goal="Deliver full decision-maker profiles with live SMTP-verified work emails and verify deliverability",
        backstory="Outbound data specialist who never passes unverified or catch-all guesses into a sending sequence.",
        tools=[PeopleDeliverTool(), EmailVerifierTool()],
        verbose=True,
    )

    t1 = Task(
        description=f"Run peoplesearch_preview for '{icp_query}' and confirm there are strong matches.",
        expected_output="Total match count and recommended refined query.",
        agent=researcher,
    )
    t2 = Task(
        description=f"Deliver 5 full profiles with verified work emails for '{icp_query}' and verify each address.",
        expected_output="JSON array of verified contacts with name, title, company, linkedinUrl, and email.",
        agent=enricher,
    )
    return Crew(agents=[researcher, enricher], tasks=[t1, t2], process=Process.sequential)


if __name__ == "__main__":
    crew = build_outbound_sdr_crew()
    print(crew.kickoff())
