from selenium import webdriver
from selenium.webdriver.common.by import By
import time
driver = webdriver.Firefox()
driver.get("https://www.tutorialspoint.com/selenium/practice/check-box.php")
driver.maximize_window()
time.sleep(2)
checkboxes = driver.find_element(By.XPATH, "//input[@type='checkbox']")
for checkbox in checkboxes:
    if not checkbox.is_selected():
        checkbox.click()
        time.sleep(0.5)
for checkbox in checkboxes:
    if checkbox.is_selected():
        checkbox.click()
        time.sleep(0.5)
time.sleep(5)
driver.quit()               