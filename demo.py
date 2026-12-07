from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False, slow_mo=600)
    context = browser.new_context(accept_downloads=True)
    page = context.new_page()

    # START: Open Root Website
    page.goto("https://the-internet.herokuapp.com")
    

    # PAGE 1: Login Page
    page.get_by_role("link", name="Form Authentication").click()
    page.fill('input[name="username"]', "tomsmith")
    page.fill('input[name="password"]', "SuperSecretPassword!")
    page.get_by_role("button", name="Login").click()

    page.wait_for_selector("text=Secure Area")
    print("Page 1 complete: Logged in.")

    # Return to main menu
    page.go_back()
    page.go_back()

    # PAGE 2: Choose Options Page
    page.get_by_role("link", name="Dropdown", exact=True).click()
    page.locator("#dropdown").select_option(label="Option 2")
    print("Page 2 complete: Selected Option 2.")

    # Return to main menu
    page.go_back()

    # PAGE 3: File Download Page
    page.get_by_role("link", name="File Download", exact=True).click()

    with page.expect_download() as download_info:
        page.locator(".example a").first.click()

    download = download_info.value
    download.save_as(download.suggested_filename)
    print(f"Page 3 complete: Downloaded '{download.suggested_filename}'")

    browser.close()

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False, slow_mo=600)
    context = browser.new_context()
    page = context.new_page()

    # START: Open Root Website
    page.goto("https://saucedemo.com")

    # PAGE 1: Login Page
    page.fill('input[data-test="username"]', "standard_user")
    page.fill('input[data-test="password"]', "secret_sauce")
    page.click('input[data-test="login-button"]')

    page.wait_for_selector("text=Products")
    print("Page 1 complete: Logged in.")

    # PAGE 2: Inventory Page (Dropdown & Add to Cart)
    page.locator('select[data-test="product-sort-container"]').select_option(label="Price (low to high)")
    page.locator('button[data-test="add-to-cart-sauce-labs-onesie"]').click()
    print("Page 2 complete: Sorted products and added item to cart.")

    # PAGE 3: Cart & Checkout Page
    page.locator('a[data-test="shopping-cart-link"]').click()
    page.locator('button[data-test="checkout"]').click()

    page.fill('input[data-test="firstName"]', "John")
    page.fill('input[data-test="lastName"]', "Doe")
    page.fill('input[data-test="postalCode"]', "12345")
    page.click('input[data-test="continue"]')
    page.click('button[data-test="finish"]')

    page.wait_for_selector("text=Thank you for your order!")
    print("Page 3 complete: Order finished successfully.")

    browser.close()

