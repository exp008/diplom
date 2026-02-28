from playwright.sync_api import sync_playwright

def run(playwright):
    browser = playwright.chromium.launch()
    page = browser.new_page()
    page.goto("http://localhost:8000/")
    page.screenshot(path="screenshot_home.png")

    page.goto("http://localhost:8000/analytics/")
    page.screenshot(path="screenshot_analytics.png")

    page.goto("http://localhost:8000/tools/")
    page.screenshot(path="screenshot_tools.png")

    page.goto("http://localhost:8000/top-up/")
    page.screenshot(path="screenshot_top_up.png")

    page.goto("http://localhost:8000/about-investments/")
    page.screenshot(path="screenshot_about_investments.png")

    page.goto("http://localhost:8000/news/")
    page.screenshot(path="screenshot_news.png")

    browser.close()

with sync_playwright() as playwright:
    run(playwright)
