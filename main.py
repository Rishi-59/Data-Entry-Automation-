import os
from pprint import pprint
from time import sleep

from dotenv import load_dotenv
from bs4 import BeautifulSoup
import requests

from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

load_dotenv()
zillow_webpage = requests.get(os.environ['ZILLOW_URL'])

soup = BeautifulSoup(zillow_webpage.content, 'html.parser')

property_list = soup.find_all('li', class_='ListItem-c11n-8-84-3-StyledListCardWrapper')

def format_price(price):
    return price.split('+')[0] if '+' in price else price.split('/')[0]

properties = [
    {
        'address' : property.select_one('address').text.strip(),
        'price' : format_price(property.select_one('span').text),
        'link' : property.select_one('a').get('href')
    }
    for property in property_list
]

def wait_for_element(locator):
    return WebDriverWait(driver, 10).until(EC.element_to_be_clickable((By.XPATH, locator)))

chrome_options = Options()
chrome_options.add_experimental_option('detach', True)

driver = webdriver.Chrome(options=chrome_options)

driver.get(os.environ['GOOGLE_FORM_URL'])


for property in properties:
    WebDriverWait(driver, 10).until(EC.url_contains('viewform'))
    input_tabs = WebDriverWait(driver, 10).until(EC.visibility_of_all_elements_located((By.XPATH, "//input[contains(@class,'whsOnd')]")))
    WebDriverWait(driver, 10).until(EC.element_to_be_clickable(input_tabs[0]))
    input_tabs[0].send_keys(property['address'])
    input_tabs[1].send_keys(property['price'])
    input_tabs[2].send_keys(property['link'])

    submit_button = wait_for_element("//div[@role='button' and .//span[normalize-space()='Submit']]")
    submit_button.click()

    submit_another_response = wait_for_element("//a[normalize-space()='Submit another response']")
    submit_another_response.click()
    sleep(1)



