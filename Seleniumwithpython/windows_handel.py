from selenium import webdriver
from selenium.webdriver.common.by import By
import  time

driver=webdriver.Chrome()
driver.get("https://demo.automationtesting.in/Windows.html")
driver.maximize_window()
driver.find_element(By.LINK_TEXT,"click").click()

# Handel value current windows
print(driver.current_window_handle)
time.sleep(10)

handels=driver.window_handles
for handle in handels:
    driver.switch_to.window(handle)
    print(driver.title)
    if driver.title == "Frames & windows":
        driver.close()

time.sleep(10)    
driver.quit()    