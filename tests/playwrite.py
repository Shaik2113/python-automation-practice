from playwright.sync_api import Page, sync_playwright

class LoginPage(Page):

    def enter_username(self, username):
        self.page.locator("#username").fill(username)

    def enter_password(self, password):
        self.page.locator("#password").fill(password)

    def click_login(self):
        self.page.locator("#login").click()

  