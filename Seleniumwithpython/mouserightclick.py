from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver import ActionChains
import time

driver = webdriver.Chrome()
driver.maximize_window()
driver.implicitly_wait(5)

# ----------- Right Click Action -------------
driver.get("https://swisnl.github.io/jQuery-contextMenu/demo.html")

right_me = driver.find_element(By.XPATH, "/html/body/div/section/div/div/div/p/span")
action = ActionChains(driver)
action.context_click(right_me).perform()  # Right-click on the element
time.sleep(2)

# ----------- Drag and Drop Action -------------
driver.get("https://www.globalsqa.com/demo-site/draganddrop/")

# The drag-drop area is inside an iframe, so switch to it first
driver.switch_to.frame(driver.find_element(By.XPATH, "//iframe[contains(@class,'demo-frame')]"))

source = driver.find_element(By.XPATH, "//img[@alt='The peaks of High Tatras']")
target = driver.find_element(By.ID, "trash")

# Perform drag and drop
action = ActionChains(driver)
action.drag_and_drop(source, target).perform()
time.sleep(3)

driver.quit()
