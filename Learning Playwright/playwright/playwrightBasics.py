from time import sleep

def test_launchingBrowser(playwright):
    browser = playwright.chromium.launch(headless=False )
    context = browser.new_context()
    page = context.new_page()
    page.goto("https://www.google.com")
    sleep(5)
    browser.close()