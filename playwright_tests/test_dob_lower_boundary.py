import pytest
from playwright.sync_api import sync_playwright

from conftest import is_accepted


@pytest.fixture(scope="function")
def page():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        context = browser.new_context()
        page = context.new_page()
        yield page
        context.close()
        browser.close()


def test_dob_lower_boundary(page, register):
    # Step 1-2: Open the registration page, enter 1990-01-01 in the DOB field and submit.
    register("1990-01-01")

    # Expected Result: The inclusive lower DOB boundary is accepted.
    assert is_accepted(page), f"1990-01-01 was rejected (url={page.url})"
