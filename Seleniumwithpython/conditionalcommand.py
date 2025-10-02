from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()

driver.get("https://demo.automationtesting.in/Windows.html")

driver.maximize_window()  # Add parentheses to call the function

# Corrected XPath and method usage
element = driver.find_element(By.XPATH, "//button[normalize-space()='click']")

print("Element is displayed:", element.is_displayed())  # Add parentheses
print("Element is enabled:", element.is_enabled())      # Add parentheses

driver.close()
driver = webdriver.Chrome()
driver.get("https://demo.automationtesting.in/Register.html")
driver.maximize_window()
Element1 =driver.find_element(By.XPATH,"//input[@value='Male']")
print("Element1 is selected:", Element1.is_selected())

driver.close()

