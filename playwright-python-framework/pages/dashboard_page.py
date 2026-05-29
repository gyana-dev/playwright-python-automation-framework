class DashboardPage:

    def __init__(self, page):
        self.page = page

    def get_dashboard_text(self):
        return self.page.locator("h6").text_content()