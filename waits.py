from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By


service_obj= Service(ChromeDriverManager().install())
driver = webdriver.Chrome(service = service_obj)
driver.implicitly_wait(10) #implicit wait

driver.get("https://testautomationpractice.blogspot.com")
driver.maximize_window()
driver.find_element(By.XPATH, "//input[@id = 'name']").send_keys("Sachin")







