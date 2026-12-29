from playwright.sync_api import Page, expect
 
 
def login(page: Page):
 
    # Open the website
    page.goto("https://www.saucedemo.com/")
 
    # Enter username
    page.locator("#user-name").fill("standard_user")
 
    # Enter password
    page.locator("#password").fill("secret_sauce")
 
    # Click login button
    page.locator("#login-button").click()