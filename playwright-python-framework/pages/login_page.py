from utils.config_reader import read_config

class LoginPage:

    def __init__(self, page):
        self.page = page
        self.config = read_config()

    def load(self):
        self.page.goto(self.config["base_url"])

    def login(self):

        self.page.fill('input[name="username"]',
                       self.config["username"])

        self.page.fill('input[name="password"]',
                       self.config["password"])

        self.page.click('button[type="submit"]')