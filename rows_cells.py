from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()

driver.get("https://testautomationpractice.blogspot.com")
driver.maximize_window()

rows = driver.find_elements(By.XPATH, "//table[@name='BookTable']/tbody/tr")
print(len(rows))
cols = driver.find_elements(By.XPATH, "//table[@name='BookTable']/tbody/tr/th")
print(len(cols))

for row in rows:
    cells = row.find_elements(By.TAG_NAME, "td")

    if (len(cells) >=4 and "Master In Selenium" in cells[0].text):
        book_name = cells[0].text
        author = cells[1].text
        subject = cells[2].text
        price = cells[3].text

        print("Book Name:",book_name)
        print("Author:",author)
        print("Subject:",subject)
        print("Price:",price)   
driver.close()