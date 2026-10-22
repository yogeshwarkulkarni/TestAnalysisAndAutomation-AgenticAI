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


def test_dob_upper_boundary(page, register):
    # Step 1-2: Open the registration page, enter 2050-12-31 in the DOB field and submit.
    register("2050-12-31")

    # Expected Result: 2050-12-31 is treated as the inclusive stated range boundary.
    assert is_accepted(page), f"2050-12-31 was rejected (url={page.url})"
