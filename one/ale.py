from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
import time


driver = webdriver.Edge()
driver.get("https://demo.automationtesting.in/Alerts.html")
driver.find_element(By.XPATH,"//*[@id='OKTab']/button").click()
driver.implicitly_wait(5)
alert = driver.switch_to.alert
print(alert.text)
alert.accept()
driver.find_element(By.XPATH,"/html/body/div[1]/div/div/div/div[1]/ul/li[2]/a").click()
driver.find_element(By.XPATH,"//*[@id='CancelTab']/button").click()
alert1 = driver.switch_to.alert
print(alert1.text)
alert1.dismiss()
time.sleep(3)
driver.find_element(By.XPATH,"/html/body/div[1]/div/div/div/div[1]/ul/li[3]/a").click()
driver.find_element(By.XPATH,"//*[@id='Textbox']/button").click()
prompt = driver.switch_to.alert
print(prompt.text)
prompt.dismiss()
driver.find_element(By.XPATH,"/html/body/div[1]/div/div/div/div[1]/ul/li[3]/a").click()
driver.find_element(By.XPATH,"//*[@id='Textbox']/button").click()
prompt = driver.switch_to.alert
print(prompt.text)
prompt.send_keys("Yes")
prompt.accept()
driver.close()
