import time
import json
import pandas as pd
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service as ChromeService
from webdriver_manager.chrome import ChromeDriverManager


driver  =  webdriver.Chrome(service=ChromeService(ChromeDriverManager().install()))
driver.get("https://owasp.org/Top10/2025/#top-102025-list")

xpath = "//h3[@id='top-102025-list']/following-sibling::ol[1]//a"

links = driver.find_elements(By.XPATH, xpath)



top_10_list = []

for link in links:
    title = link.text
    url = link.get_attribute('href')
    top_10_dict = {
        "Title": title,
        "URL": url
    }   
    top_10_list.append(top_10_dict)
    print(f"Text: {link.text} - URL: {link.get_attribute('href')}")


df = pd.DataFrame(top_10_list)

df.to_csv("owasp_top_10.csv", index=False)   