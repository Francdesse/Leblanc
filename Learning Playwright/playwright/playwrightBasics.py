from multiprocessing.resource_sharer import stop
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
    # searchResults = page.locator('[role="listitem"] .s-line-clamp-3.s-link-style.a-text-normal ,href').filter(has_text= "2026 Mac mini desktop computer M6 chip")
    # print(searchResults.count())
    # searchResults.get_by_text("Add to cart").click() #use this if the elements are unique

    frstresult = page.locator("//h2//span[contains(text(), '2026 Mac mini desktop computer M6 chip')]")
    frstresult.nth(1).click()#playwright's way of using a list

    sleep(5)

#asserting
    #get title
    itemtitle = page.locator('#productTitle').text_content()
    assert "Apple 2026 Mac mini desktop computer M6 chip" in itemtitle