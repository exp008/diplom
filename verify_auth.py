from playwright.sync_api import sync_playwright

def run(playwright):
    browser = playwright.chromium.launch()
    context = browser.new_context()
    page = context.new_page()

    # Attempt to go to dashboard unauthenticated
    page.goto("http://localhost:8000/")

    # Should redirect to login
    page.wait_for_selector("#id_username", state="visible")
    page.screenshot(path="screenshot_login.png")

    # Login as admin
    page.fill("#id_username", "admin")
    page.fill("#id_password", "admin")
    page.click("button:has-text('Войти')")

    # Wait for the network to be idle to ensure the page has loaded
    page.wait_for_load_state("networkidle")
    page.screenshot(path="screenshot_dashboard_logged_in.png")

    # Check if we can find the Admin link
    print("Welcome visible:", page.is_visible("text=Добро пожаловать, admin"))
    print("Admin link visible:", page.is_visible("text=Панель Админа"))

    # Test logout
    page.click("button:has-text('Выйти')")
    page.wait_for_selector("#id_username", state="visible")
    page.screenshot(path="screenshot_logged_out.png")

    browser.close()

with sync_playwright() as playwright:
    run(playwright)
