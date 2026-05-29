from pages.login_page import LoginPage
from pages.dashboard_page import DashboardPage
from utils.screenshot_helper import take_screenshot

def test_valid_login(page):

    login = LoginPage(page)
    dashboard = DashboardPage(page)

    login.load()
    login.login()

    try:
        assert dashboard.get_dashboard_text() == "Dashboard"

    except Exception:
        take_screenshot(page)
        raise