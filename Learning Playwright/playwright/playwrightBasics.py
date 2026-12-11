from time import sleep

from playwright.sync_api import Page


def test_launchingBrowser(playwright):
    browser = playwright.chromium.launch(headless=False )
    context = browser.new_context()
    page = context.new_page()
    page.goto("https://www.amazon.com/")
    sleep(5)

    #search for mac mini
def test_launchingBrows(page:Page ):
    page.goto("https://www.amazon.com/")
    sleep(5)

    #searching mac mini
    page.locator("#twotabsearchtextbox").fill("Mac mini")
    page.locator("#nav-search-submit-button").click()
    sleep(5)
    #try:
    page.locator("#\37 38e116b-d2fa-483c-899a-3cd488233ca1 > div > div > span > div > div > div > div.puisg-col.puisg-\
        col-0-of-4.puisg-col-0-of-8.puisg-col-4-of-12.puisg-col-8-of-16.puisg-col-12-of-20.puisg-col-12-of-24.puis-list-\
        col-right > div > div > div.a-section.a-spacing-none.puis-\
        padding-right-small.s-title-instructions-style > a > h2 > span").click()

    sleep(5)
