from selenium import webdriver
from selenium.webdriver.common.by import By

driver=webdriver.Chrome()

driver.get("https://www.nopcommerce.com/en?srsltid=AfmBOopNo_BphjKLww8eWU5yZDF3poONT2TMlldDiIvOMn5EG9K7nJqW")

links=driver.find_elements(By.TAG_NAME,"a")
print("Links Present on webpage :",len(links))

for link in links:
    print(link.text)


# how clicking on link 
# driver.find_element(By.LINK_TEXT,"Shopping cart").click()

driver.find_element(By.PARTIAL_LINK_TEXT,"GET").click()

driver.close()