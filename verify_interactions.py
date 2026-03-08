from playwright.sync_api import sync_playwright

def run(playwright):
    browser = playwright.chromium.launch()
    context = browser.new_context()
    page = context.new_page()

    # Verify my_account modal and adding an item
    page.goto("http://localhost:8000/")
    page.click("button:has-text('Добавить актив')")
    page.wait_for_selector("#addAssetModal", state="visible")
    page.fill("#assetTitle", "NVDA")
    page.fill("#assetOpen", "100.00")
    page.fill("#assetClose", "110.00")
    page.screenshot(path="screenshot_add_modal.png")
    page.click("button[type='submit']:has-text('Добавить')")
    page.wait_for_load_state("networkidle")
    page.screenshot(path="screenshot_my_account_after_add.png")

    # Verify delete works
    page.click("tr:has-text('NVDA') button[title='Удалить']")
    page.wait_for_load_state("networkidle")
    page.screenshot(path="screenshot_my_account_after_delete.png")

    # Verify Analytics chart interaction
    page.goto("http://localhost:8000/analytics/")
    page.click("button[data-tf='1M']")
    page.wait_for_timeout(500) # wait for animation
    page.screenshot(path="screenshot_analytics_1m.png")

    # Verify News filter
    page.goto("http://localhost:8000/news/")
    page.click("#categoryFilterBtn")
    # Add force=True because bootstrap dropdowns sometimes overlap
    page.click("a[data-filter='Компании']", force=True)
    page.wait_for_timeout(500)
    page.screenshot(path="screenshot_news_filtered.png")

    browser.close()

with sync_playwright() as playwright:
    run(playwright)
