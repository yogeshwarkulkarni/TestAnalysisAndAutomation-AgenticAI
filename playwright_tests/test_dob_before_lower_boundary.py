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


def test_dob_before_lower_boundary(page, register):
    # Step 1-2: Open the registration page, enter 1989-12-31 in the DOB field and submit.
    register("1989-12-31")

    # Expected Result: DOB before 1990-01-01 is rejected and submission is blocked.
    assert not is_accepted(page), "1989-12-31 was accepted; DOB range is not enforced"
