from selenium import webdriver
import time

driver = webdriver.Chrome()
driver.get("https://imeetify.com/login")
driver.maximize_window()
time.sleep(4)
driver.find_element("xpath","/html/body/main/div[3]/div/div[1]/div/form/div[2]/div/input").send_keys("abdul000@gmail.com")
time.sleep(3)
driver.find_element("xpath","/html/body/main/div[3]/div/div[1]/div/form/div[3]/div/div/input").send_keys("Abdul123")
time.sleep(3)
driver.find_element("xpath","/html/body/main/div[3]/div/div[1]/div/form/div[5]/button").click()

driver.quit()