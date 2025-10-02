from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys

driver=webdriver.Chrome()
#driver=webdriver.Firefox()
driver.get("https://www.orangehrm.com/")

print("page title :" ,driver.title)

print("Current page URL :",driver.current_url)

print("HTML Code:",driver.page_source)

driver.close()