from selenium import webdriver
from selenium.webdriver.common.by import By

driver=webdriver.Chrome()
driver.maximize_window()
driver.implicitly_wait(3)
driver.get("https://www.tutorialspoint.com/selenium/practice/webtables.php")

