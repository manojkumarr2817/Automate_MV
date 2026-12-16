import time
from selenium import webdriver
from selenium.webdriver.common.by import By

# 1. Launch the browser (Chrome)
driver = webdriver.Chrome()

# 2. Open the login page
driver.get("https://mediavu.bydeluxe.com/login?referrer=unauthorized-access")
time.sleep(10)  # Wait for the page to load

# 3. Locate the fields and enter credentials
driver.find_element(By.ID, "email").send_keys("RManoj.NBCSupport@bydeluxe.com")
driver.find_element(By.ID, "password").send_keys("nbcsupport4rm")

# 4. Click the login button
driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()
# Keep the browser open for 10 seconds to verify login
time.sleep(25)
driver.get("https://mediavu.bydeluxe.com/messages")
time.sleep(20)
driver.find_element(By.CLASS_NAME, "ouic-button.primary").click()
time.sleep(20)
driver.quit()
