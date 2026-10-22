import base64
import os

from agent_framework import MCPStdioTool
from agents.factory import create_agent
from dotenv import load_dotenv

load_dotenv()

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


def build_jira_story_analyst_agent(client):
    return create_agent(
        client=client,
        name="Jira Story Analyst agent",
        description="This agent analyses Jira user story from jira project",
        instruction="""You are a senior QA analyst. Analyse the Jira user story and application registration page link provided and summarise what needs to be tested. 
        Cover happy path, negative cases, and edge cases only for functional testing.
        Do NOT analyse non-functional aspects and Do NOT write test cases yet. Be concise.""",
        tools=[atlassian_mcp]

    )
