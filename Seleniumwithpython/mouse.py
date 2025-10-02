from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver import ActionChains
import time

# -------------------- 1. Right Click --------------------
driver = webdriver.Chrome()
driver.maximize_window()
driver.implicitly_wait(3)

print("Running: Right Click Test")
driver.get("https://swisnl.github.io/jQuery-contextMenu/demo.html")

right_click_element = driver.find_element(By.XPATH, "/html/body/div/section/div/div/div/p/span")
actions = ActionChains(driver)
actions.context_click(right_click_element).perform()  # Right-click action
time.sleep(3)
driver.quit()


# -------------------- 2. Drag and Drop --------------------
driver = webdriver.Chrome()
driver.maximize_window()
driver.implicitly_wait(3)

print("Running: Drag and Drop Test")
driver.get("https://www.globalsqa.com/demo-site/draganddrop/")

# Switch to iframe containing the draggable elements
driver.switch_to.frame(driver.find_element(By.CSS_SELECTOR, ".demo-frame"))

source = driver.find_element(By.XPATH, "//img[@alt='The peaks of High Tatras']")
target = driver.find_element(By.ID, "trash")

actions = ActionChains(driver)
actions.drag_and_drop(source, target).perform()
time.sleep(3)
driver.quit()


# -------------------- 3. Double Click --------------------
driver = webdriver.Chrome()
driver.maximize_window()
driver.implicitly_wait(3)

print("Running: Double Click Test")
driver.get("https://testautomationpractice.blogspot.com/")

double = driver.find_element(By.XPATH, "//h2[normalize-space()='Double Click']")
driver.execute_script("arguments[0].scrollIntoView();", double)
time.sleep(2)

double_click_btn = driver.find_element(By.XPATH, "//button[normalize-space()='Copy Text']")
actions = ActionChains(driver)
actions.double_click(double_click_btn).perform()  # Double-click action
time.sleep(3)
driver.quit()


# -------------------- 4. Mouse Hover --------------------
driver = webdriver.Chrome()
driver.maximize_window()
driver.implicitly_wait(3)

print("Running: Mouse Hover Test")
driver.get("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")

# Login to OrangeHRM
driver.find_element(By.XPATH, "//input[@placeholder='Username']").send_keys("Admin")
driver.find_element(By.XPATH, "//input[@placeholder='Password']").send_keys("admin123")
driver.find_element(By.XPATH, "//button[@type='submit']").click()
time.sleep(3)

# Move to Admin dropdown
user_menu = driver.find_element(By.XPATH, "//p[@class='oxd-userdropdown-name']")
actions = ActionChains(driver)
actions.move_to_element(user_menu).click().perform()

time.sleep(3)
driver.quit()
