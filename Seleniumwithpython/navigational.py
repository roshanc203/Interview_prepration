from selenium import webdriver
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.by import By
import time
driver=webdriver.Firefox()
driver.get("https://demo.automationtesting.in/Windows.html")
print(driver.title)
driver.maximize_window
driver.get("https://www.youtube.com/")

driver.back()
time.sleep(5)
print(driver.title)
time.sleep(5)
driver.forward()

print(driver.title)
driver.quit()