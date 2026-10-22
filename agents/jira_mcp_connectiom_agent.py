import asyncio
import base64
import os
from agent_framework import Agent, tool, MCPStdioTool
from agent_framework_openai import OpenAIChatClient
from dotenv import load_dotenv

load_dotenv()


async def main():
    # Initializing the LLM
    client = OpenAIChatClient(model=os.getenv("OPENAI_MODEL"),
                              api_key=os.getenv("OPENAI_API_KEY"))

    USER_EMAIL = os.getenv("JIRA_USER_EMAIL")
    API_TOKEN = os.getenv("JIRA_API_TOKEN")

    credentials = f"{USER_EMAIL}:{API_TOKEN}"
    base64_encoded_auth = base64.b64encode(credentials.encode('utf-8')).decode('utf-8')

    atlassian_mcp = MCPStdioTool(name="jira_mcp",
                                 command="npx",
                                 args=["-y",
                                       "mcp-remote",
                                       "https://mcp.atlassian.com/v1/mcp",
                                       "--header",
                                       f"Authorization: Basic {base64_encoded_auth}"
                                       ])

    # First agent with local MCP server tool
    jira_agent = Agent(name="jira_agent",
                       instructions="You are a senior QA analyst. Analyse the Jira user story provided and summarise what needs to be tested."
                                    "Cover happy path, negative cases, and edge cases only for functional testing. "
                                    "Do NOT analyse non-functional aspects and Do NOT write test cases yet. Be concise.",
                       client=client,
                       tools=[atlassian_mcp])

    # Execute this agent
    try:
        async with atlassian_mcp:
            response = await jira_agent.run(
                "using the site URL 'https://ypkulkarni123.atlassian.net/' as the cloudId. "
                "Fetch user Story from Jira project with space key 'RDAA' and "
                "issue key 'RDAA-1' and do initial analysis")
        print(response.text)
    finally:
        await asyncio.sleep(2)


if __name__ == '__main__':
    asyncio.run(main())
