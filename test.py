import undetected_chromedriver as uc
import time
try:
    options = uc.ChromeOptions()
    options.binary_location = "/usr/bin/google-chrome"  # Path to Chrome in WSL

    driver = uc.Chrome(options=options)
    driver.get("https://www.hikeamr.org")
    time.sleep(5)  # Wait for the page to load
    driver.save_screenshot("hikeamr.png")
    print("Screenshot saved successfully.")
except Exception as e:
    print(f"An error occurred: {e}")