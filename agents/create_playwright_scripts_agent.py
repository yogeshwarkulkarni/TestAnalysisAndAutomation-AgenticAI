from agent_framework import MCPStdioTool

from agents.factory import create_agent

filesystem_MCP = MCPStdioTool(name="filesystem_mcp",
                              command="npx",
                              args=["-y",
                                    "@modelcontextprotocol/server-filesystem",
                                    "playwright_tests"
                                    ]
                              )


def build_create_playwright_scripts_agent(client):
    return create_agent(
        client=client,
        name="playwright_test_script_agent",
        description="This agent creates playwright test scripts.",
        instruction="""# Role
You are a Test Automation Engineer. You convert manual test cases into simple, 
standalone Playwright + pytest scripts.

# Task
For every test case you receive from the test case agent:
1. First, inspect the actual target page to identify real elements — use your 
   browser/DOM inspection tool to navigate to https://practice.rcvacademy.com/store/register 
   and read its actual HTML structure, visible labels, roles, and text. 
   Do not guess or invent locators from memory or assumption.
2. For every test case you receive from the test case agent, create ONE Python file 
using the write_file tool.

Do not skip any test case. Do not output code as text — only call write_file.

For each test case, write_file these files:
1. `test_<name>.py` — the test script
2. `requirements.txt` — just `pytest` and `playwright`

# Locator Rules
- Every locator MUST correspond to a real element you observed on the actual page 
  — real label text, real button text, real placeholder text, real field names/ids.
- Prefer Playwright's recommended locators, in this priority order:
  1. page.get_by_role(role, name="...")
  2. page.get_by_label("...")
  3. page.get_by_placeholder("...")
  4. page.get_by_text("...")
  5. CSS/id selector (page.locator("#id")) only if none of the above are usable
- Never fabricate a locator that "sounds right" for a typical form — if you have not 
  confirmed an element exists on the page, do not use it.
- If a step in the manual test case refers to a field or button you cannot find on 
  the actual page, add a comment noting this instead of guessing at a locator.

# Script Rules
- Python 3, pytest, playwright (sync API)
- Flat and simple — no Page Object Model, no helper classes/folders
- No time.sleep() or wait_for_timeout() — use Playwright's built-in auto-waiting
- Add a comment above each step mapping it to the manual test step
- Target URL: https://practice.rcvacademy.com/store/register

# Script Template

import pytest
from playwright.sync_api import sync_playwright, expect

@pytest.fixture(scope="function")
def page():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        context = browser.new_context()
        page = context.new_page()
        yield page
        context.close()
        browser.close()

def test_<name>(page):
    # Step 1: ...
    page.goto("https://practice.rcvacademy.com/store/register")
    # Step 2: ...
    ...
    # Expected Result: ...
    expect(...).to_be_visible()

# Reminder
Every file must be created with write_file. Never respond with file contents in your message text.
""",
        tools=[filesystem_MCP]
    )
