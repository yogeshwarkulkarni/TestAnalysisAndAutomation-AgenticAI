import uuid

import pytest

REGISTER_URL = "https://practice.rcvacademy.com/store/register"


@pytest.fixture
def register(page):
    """Fill the registration form with valid data plus the given DOB and submit it.

    The site only accepts public email providers, so a random Gmail-style
    address is used to avoid "email already registered" errors between runs.
    """

    def _register(dob):
        page.goto(REGISTER_URL)
        page.fill("#reg-first-name", "Test")
        page.fill("#reg-last-name", "User")
        page.fill("#reg-email", f"pwtest.{uuid.uuid4().hex[:12]}@gmail.com")
        page.fill("#reg-dob", dob)
        page.fill("#reg-password", "Passw0rd!23")
        page.fill("#reg-confirm-password", "Passw0rd!23")
        page.check("#reg-terms")
        page.check("#reg-gdpr-consent")
        # Wait for the POST round-trip; wait_for_load_state() alone can return
        # before navigation starts and leave page.url still on /register.
        with page.expect_response(
            lambda r: r.request.method == "POST" and "/store/register" in r.url
        ) as response_info:
            page.click("#reg-submit-btn")
        page.wait_for_load_state()

        # The site rate-limits registrations; a 429 must not be mistaken for a
        # DOB validation rejection.
        if response_info.value.status == 429:
            pytest.skip("Registration rate-limited by the server (HTTP 429); retry later.")

    return _register


def is_accepted(page):
    """A successful registration redirects away from /store/register with no error alert."""
    return (
        not page.url.rstrip("/").endswith("/store/register")
        and page.locator(".store-alert-error").count() == 0
    )
