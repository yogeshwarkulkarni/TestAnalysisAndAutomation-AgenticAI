import asyncio
import os

from agent_framework.openai import OpenAIChatClient
from dotenv import load_dotenv

from agents.create_detailed_test_case_agent import build_create_detailed_test_cases_agent
from agents.create_playwright_scripts_agent import build_create_playwright_scripts_agent, filesystem_MCP
from agents.create_test_scenarios_agent import build_create_test_scenarios_agent
from agents.jira_story_analyst_agent import build_jira_story_analyst_agent, atlassian_mcp
from hitl.hitl_feedback import watch_and_get_feedback
from workflow.seqential_workflow import build_sequential_workflow

load_dotenv()

client = OpenAIChatClient(
    model=os.getenv("OPENAI_MODEL"),
    api_key=os.getenv("OPENAI_API_KEY")
)

jira_story_analyst_agent = build_jira_story_analyst_agent(client)
build_create_test_scenario_agent = build_create_test_scenarios_agent(client)
detailed_test_agent = build_create_detailed_test_cases_agent(client)
playwright_test_agent = build_create_playwright_scripts_agent(client)

# Build workflow
workflow = build_sequential_workflow(jira_story_analyst_agent, build_create_test_scenario_agent, detailed_test_agent,
                                     playwright_test_agent).build()


async def main():
    initial_promt = (

        """Using the site URL 'https://ypkulkarni123.atlassian.net/'
    as the cloudId.Fetch user Story from Jira project with space key 'RDAA'
    and issue key 'RDAA-2' and do initial analysis"""
    )
    # Connect MCP servers here so they are opened and closed in the same task
    async with atlassian_mcp, filesystem_MCP:
        stream = workflow.run(initial_promt, stream=True)
        human_feedback = await watch_and_get_feedback(stream)

        while human_feedback is not None:
            # Run the workflow until there is no more human feedback to provide,
            print("\n Resuming with your feedback...\n")
            stream = workflow.run(stream=True, responses=human_feedback)
            human_feedback = await watch_and_get_feedback(stream)

        result = await stream.get_final_response()
        print("\nDone!")

    for message in result.get_outputs():
        print(message)
        print("-" * 80)


if __name__ == '__main__':
    asyncio.run(main())
