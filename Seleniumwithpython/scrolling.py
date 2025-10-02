from selenium import webdriver
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()
driver.maximize_window()
driver.get("https://www.worldometers.info/geography/flags-of-the-world/")
driver.implicitly_wait(3)

# # Scroll down the page by 1000 pixels
# driver.execute_script("window.scrollBy(0, 1000)")
# time.sleep(3)

# Scroll down the page till the element is visible
# flag = driver.find_element(By.XPATH, "//img[@alt='India']")
# driver.execute_script("arguments[0].scrollIntoView();", flag)
# time.sleep(3) 

# Scroll down page till end
driver.execute_script("window.scrollBy(0, document.body.scrollHeight);")
time.sleep(3)
driver.quit()