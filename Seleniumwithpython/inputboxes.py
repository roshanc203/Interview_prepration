from selenium import webdriver
from selenium.webdriver.common.by import By

# Launch Chrome browser
driver = webdriver.Chrome()
driver.get("https://demoqa.com/automation-practice-form")
driver.maximize_window()

# Find all input boxes using a common class name
input_boxes = driver.find_elements(By.CLASS_NAME, "mr-sm-2")
print("Number of input boxes:", len(input_boxes))

# Check if the First Name field is displayed
status_displayed = driver.find_element(By.ID, "firstName").is_displayed()
print("Is 'First Name' field displayed? :", status_displayed)

# Check if the First Name field is enabled
status_enabled = driver.find_element(By.ID, "firstName").is_enabled()
print("Is 'First Name' field enabled? :", status_enabled)

# Enter value into the First Name text box
driver.find_element(By.ID, "firstName").send_keys("Roshan")

# Get Current data 
current_data = driver.find_element(By.ID, "firstName").get_attribute("value")
print("Current value in 'First Name' field:", current_data)

driver.close()
