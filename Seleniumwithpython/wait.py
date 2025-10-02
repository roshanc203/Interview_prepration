from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as ECI
driver=webdriver.Chrome()

driver.get("https://www.expedia.co.in/")

driver.maximize_window()

driver.find_element(By.XPATH,"//button[@aria-label='Where to?, London, England, United Kingdom']").click()

driver.find_element(By.XPATH,"//button[@aria-label='London England, United Kingdom']").click()

driver.find_element(By.XPATH,"//button[@id='search_button']").click()
wait=WebDriverWait(driver,10)

element=wait.until(ECI.element_to_be_clickable(By.XPATH,"(//a[@class='uitk-card-link'])[3]"))
element.click()

driver.close()
# driver.implicitly_wait(10) # seconds

# assert "YouTube" in driver.title



