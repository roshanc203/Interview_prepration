from selenium import webdriver
from selenium.webdriver.common.by import By
# from selenium.webdriver.common.by import Keys
import time

driver=webdriver.Chrome()

driver.get("https://demo.automationtesting.in/Windows.html")

print("page title :" ,driver.title)

driver.find_element(By.XPATH,"//a[@href='http://www.selenium.dev']//button[@class='btn btn-info'][normalize-space()='click']").click()
time.sleep(5)

driver.quit()
# driver.close()
# time.sleep(5)