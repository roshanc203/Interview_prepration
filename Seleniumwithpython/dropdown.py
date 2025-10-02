from selenium import webdriver
from selenium.webdriver.common.by import By
import time


driver = webdriver.Chrome()
driver.get("https://demoqa.com/automation-practice-form")
driver.maximize_window()
time.sleep(2)

# Scroll to "Select State" dropdown

scroll_element = driver.find_element(By.XPATH, "//div[contains(text(),'Select State')]")
driver.execute_script("arguments[0].scrollIntoView(true);", scroll_element)
time.sleep(1)

# Click the dropdown to open it

scroll_element.click()
time.sleep(1)

# Click the option (e.g., NCR)

state_option = driver.find_element(By.XPATH, "//div[text()='NCR']")
state_option.click()
time.sleep(1)

# Optional: Close browser
driver.quit()
