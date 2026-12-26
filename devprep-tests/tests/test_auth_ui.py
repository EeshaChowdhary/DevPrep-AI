
import uuid
import requests
from playwright.sync_api import Page, expect

BASE_URL = "http://localhost:5173"
API_URL = "http://localhost:8000"

PASSWORD = "TestPass123!"


def create_test_user():
    """Create a fresh test account through the backend API."""
    unique_id = uuid.uuid4().hex

    user = {
        "email": f"qa_{unique_id}@example.com",
        "username": f"qa_{unique_id[:8]}",
        "password": PASSWORD,
    }

    response = requests.post(
        f"{API_URL}/api/v1/auth/register",
        json=user,
        timeout=10,
    )
    response.raise_for_status()

    return user


def test_registration_success(page: Page):
    """Verify that a new user can register through the UI."""
    unique_id = uuid.uuid4().hex

    email = f"qa_{unique_id}@example.com"
    username = f"qa_{unique_id[:8]}"

    page.goto(f"{BASE_URL}/register")

    page.locator('input[type="email"]').fill(email)
    page.locator('input[autocomplete="username"]').fill(username)
    page.locator('input[type="password"]').fill(PASSWORD)

    page.get_by_role("button", name="Create account").click()

    expect(page).to_have_url(f"{BASE_URL}/")


def test_login_success(page: Page):
    """Verify that an existing user can log in."""
    user = create_test_user()

    page.goto(f"{BASE_URL}/login")

    page.locator('input[type="email"]').fill(user["email"])
    page.locator('input[type="password"]').fill(user["password"])

    page.get_by_role("button", name="Log in").click()

    expect(page).to_have_url(f"{BASE_URL}/")


def test_login_wrong_password(page: Page):
    """Verify that an incorrect password displays an error."""
    user = create_test_user()

    page.goto(f"{BASE_URL}/login")

    page.locator('input[type="email"]').fill(user["email"])
    page.locator('input[type="password"]').fill("WrongPassword123!")

    page.get_by_role("button", name="Log in").click()

    expect(page.get_by_text("Incorrect email or password")).to_be_visible()


def test_dashboard_requires_login(page: Page):
    """Verify that unauthenticated users are redirected to login."""
    page.goto(f"{BASE_URL}/")

    expect(page).to_have_url(f"{BASE_URL}/login")

