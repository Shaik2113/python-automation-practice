import sys
from pathlib import Path

from playwright.sync_api import Page, expect

# Add tests folder to Python import path
TESTS_DIR = Path(__file__).resolve().parent
if str(TESTS_DIR) not in sys.path:
    sys.path.insert(0, str(TESTS_DIR))

# Import reusable login function
from utils.login_function import login


def test_login(page: Page):
    # Call reusable login function
    login(page)

    # Verify successful login
    expect(page).to_have_url(
        "https://www.saucedemo.com/inventory.html"
    )
 