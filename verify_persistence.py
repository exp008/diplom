from playwright.sync_api import sync_playwright

def run(playwright):
    browser = playwright.chromium.launch(headless=True)
    context = browser.new_context()
    page = context.new_page()

    # 1. Login
    page.goto("http://localhost:8000/login/")
    page.fill("#id_username", "admin")
    page.fill("#id_password", "admin")
    page.click("button:has-text('Войти')")

    # 2. Go to dashboard and add asset
    page.wait_for_selector("text=Добро пожаловать, admin", state="visible")
    page.click("button:has-text('Добавить актив')")
    page.wait_for_selector("#addAssetModal", state="visible")
    page.fill("#assetTitle", "PERSIST")
    page.fill("#assetOpen", "55.00")
    page.fill("#assetClose", "60.00")
    page.click("button[type='submit']:has-text('Добавить')")
    page.wait_for_load_state("networkidle")

    # Take screenshot after add
    page.screenshot(path="screenshot_persistence_1_added.png")
    assert page.is_visible("text=PERSIST")

    # 3. Logout
    page.click("button:has-text('Выйти')")
    page.wait_for_selector("#id_username", state="visible")

    # 4. Login again
    page.fill("#id_username", "admin")
    page.fill("#id_password", "admin")
    page.click("button:has-text('Войти')")
    page.wait_for_selector("text=Добро пожаловать, admin", state="visible")

    # 5. Verify asset persists
    page.screenshot(path="screenshot_persistence_2_verified.png")
    assert page.is_visible("text=PERSIST")

    # 6. Clean up
    page.click("tr:has-text('PERSIST') button[title='Удалить']")
    page.wait_for_load_state("networkidle")

    browser.close()

with sync_playwright() as playwright:
    run(playwright)
