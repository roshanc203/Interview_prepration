from selenium import webdriver
from selenium.webdriver.common.by import By
from time import sleep

driver = webdriver.Chrome()
driver.get("https://demoqa.com/automation-practice-form")
driver.maximize_window()
sleep(3)

# ✅ Scroll to gender radio button's label
radio_label = driver.find_element(By.XPATH, "//label[@for='gender-radio-1']")
driver.execute_script("arguments[0].scrollIntoView(true);", radio_label)

# ✅ Click via label (input is hidden)
radio_input = driver.find_element(By.ID, "gender-radio-1")
print("Radio selected before click:", radio_input.is_selected())
radio_label.click()
print("Radio selected after click:", radio_input.is_selected())

# ✅ Scroll to checkbox label
checkbox_label = driver.find_element(By.XPATH, "//label[@for='hobbies-checkbox-1']")
driver.execute_script("arguments[0].scrollIntoView(true);", checkbox_label)

# ✅ Checkbox interaction
checkbox_input = driver.find_element(By.ID, "hobbies-checkbox-1")
print("Checkbox selected before click:", checkbox_input.is_selected())
checkbox_label.click()
print("Checkbox selected after click:", checkbox_input.is_selected())

driver.quit()
