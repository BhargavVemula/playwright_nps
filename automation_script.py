import os
from datetime import datetime, timedelta
from playwright.sync_api import sync_playwright

def run_automation():
    # Calculate yesterday's date programmatically
    yesterday = datetime.now() - timedelta(days=1)
    yesterday_str = yesterday.strftime("%Y-%m-%d")
    print(f"Target filter date (Yesterday): {yesterday_str}")

    with sync_playwright() as p:
        # Docker requires headless=True as there is no visual display screen
        print("Launching headless Chromium browser...")
        browser = p.chromium.launch(headless=True)
        
        # Enable download interception
        context = browser.new_context(accept_downloads=True)
        page = context.new_page()

        # 1. Login to the Website
        print("Navigating to login page...")
        page.goto("https://etisalatvoc.qualtrics.com/homepage/ui") # <-- Replace URL
        
        page.fill("input#username", "wajidali@eand.com")
        page.fill("input#password", "wajidali@eand.com")
        page.click("button#login-btn")
        # 2. Search for 'hrading'
        print("Searching for 'hrading'...")
        page.fill("input[name='search']", "hrading") # <-- Replace selector
        page.keyboard.press("Enter")

        # 3. Click 'Service Request'
        print("Navigating to Service Request...")
        page.click("text=Service Request")

        # 4. Navigate to 'Data and Analytics'
        print("Opening Data and Analytics...")
        page.click("text=Data and Analytics")

        # 5. Click 'Add Filters'
        print("Clicking Add Filters...")
        page.click("button#add-filters-button")      # <-- Replace selector

        # 6. Select 'Survey Metadata' from dropdown
        print("Selecting 'Survey Metadata'...")
        page.click(".filter-dropdown-class")         # <-- Replace selector
        page.click("text=Survey Metadata")

        # 7. Click 'StartDate'
        print("Opening StartDate options...")
        page.click("text=StartDate")

        # 8. Select 'Yesterday'
        print("Selecting filter value: 'Yesterday'...")
        page.click("text=Yesterday")

        # 9. Handle Export / Download File
        print("Triggering data export...")
        try:
            with page.expect_download(timeout=60000) as download_info:
                page.click("button#export-data-btn") # <-- Replace selector
            
            download = download_info.value
            
            # Save directly into the designated container folder
            target_path = f"/app/downloads/{download.suggested_filename}"
            download.save_as(target_path)
            print(f"Success! File successfully saved inside container to: {target_path}")
            
        except Exception as e:
            print(f"Download event failed or timed out: {e}")

        # Clean up
        context.close()
        browser.close()
        print("Browser session closed cleanly.")

if __name__ == "__main__":
    run_automation()
