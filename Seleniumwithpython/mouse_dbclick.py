from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver import ActionChains
import time
driver=webdriver.Chrome()
driver.maximize_window()
driver.implicitly_wait(3)

driver.get("https://testautomationpractice.blogspot.com/")
double=driver.find_element(By.XPATH,"//h2[normalize-space()='Double Click']")
driver.execute_script("arguments[0].scrollIntoView();",double)

time.sleep(3)

copy=driver.find_element(By.XPATH,"//button[normalize-space()='Copy Text']")
actions=ActionChains(driver)

actions.double_click(copy).perform() # Double click on button

time.sleep(3)
driver.quit()


