import pytest
from playwright.sync_api import sync_playwright


@pytest.fixture(scope="function")
def page():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        context = browser.new_context()
        page = context.new_page()
        yield page
        context.close()
        browser.close()


@pytest.mark.skip(
    reason="Not automatable: the DOB has no client-side validation, so any age check runs on the server, and Playwright cannot move the server clock to 2091."
)
def test_age_exactly_100(page):
    # Step 1: Configure the test clock to 2091-06-15 (required to test this
    # boundary while also keeping the DOB within the specified 1990-2050 range).
    # Step 2: Open the registration page and enter DOB 1991-06-15.
    page.goto("https://practice.rcvacademy.com/store/register")
    page.fill("#reg-dob", "1991-06-15")

    # Expected Result: A registrant exactly 100 years old is accepted.
