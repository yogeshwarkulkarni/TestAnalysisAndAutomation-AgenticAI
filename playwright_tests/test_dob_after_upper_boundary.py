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


def test_dob_after_upper_boundary(page, register):
    # Step 1-2: Open the registration page, enter 2051-01-01 in the DOB field and submit.
    register("2051-01-01")

    # Expected Result: DOB after 2050-12-31 is rejected and submission is blocked.
    assert not is_accepted(page), "2051-01-01 was accepted; DOB range is not enforced"
