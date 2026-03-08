from playwright.sync_api import sync_playwright

def run(playwright):
    browser = playwright.chromium.launch()
    page = browser.new_page()
    page.goto("http://localhost:8000/")

    # Wait for the network to be idle to ensure external icons/fonts load
    page.wait_for_load_state("networkidle")
    page.screenshot(path="screenshot_home.png")

    browser.close()

with sync_playwright() as playwright:
    run(playwright)
