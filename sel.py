from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
print("Starting Test...")
driver = webdriver.Chrome()
print("Opening Google...")
driver.get("https://www.google.com")
print("Finding Search Box...")
search_box = driver.find_element(By.NAME, "q")
print("Typing 'MIT college'...")
search_box.send_keys("MIT college")
search_box.send_keys(Keys.RETURN)
print("Search executed successfully!")
input("Press Enter to close the browser...")
print("Closing browser...")
driver.quit()
print("Test completed!")