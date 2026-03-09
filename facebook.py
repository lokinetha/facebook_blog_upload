from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

# Initialize Chrome WebDriver
driver = webdriver.Chrome()

# Navigate to Facebook
driver.get("https://www.facebook.com")

# Maximize the window
driver.maximize_window()

# Wait for the page elements to load
wait = WebDriverWait(driver, 20)

# Enter email or phone number
wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="email"]'))).send_keys('email')

# Enter password
wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="pass"]'))).send_keys('pass')

# Click on the login button
wait.until(EC.element_to_be_clickable((By.NAME, "login"))).click()
# Allow time for login to complete and page to load
time.sleep(10)

# Click on the "Menu" button using JavaScript
try:
    menu_button = wait.until(EC.presence_of_element_located((By.XPATH, '//div[@aria-label="Menu" and @role="button"]')))
    driver.execute_script("arguments[0].click();", menu_button)
except Exception as e:
    print(f"Failed to interact with Menu button: {e}")

# Allow time for the menu to open
time.sleep(5)

# Click on the "Create Post" button from the menu using JavaScript
try:
    post_option = wait.until(EC.presence_of_element_located((By.XPATH, '//span[contains(text(), "Post")]')))
    driver.execute_script("arguments[0].click();", post_option)
    time.sleep(5)
except Exception as e:
    print(f"Failed to interact with Post option: {e}")

try:
    # Adjusted XPath to target the inner text box
    post_input_field = wait.until(EC.presence_of_element_located((By.XPATH,  '//div[@role="presentation"]//div[contains(@class,"x78zum5 xl56j7k")]//div[@contenteditable="true"]')))

    wait.until(EC.visibility_of(post_input_field))

    post_input_field.click()
    post_input_field.send_keys("Hi,there")
    time.sleep(2)
except Exception as e:
    print(f"Failed to enter text into the post field: {e}")

try:
    post_button = wait.until(EC.element_to_be_clickable((By.XPATH, '//div[@aria-label="Post" or @role="button" and text()="Post"]')))
    post_button.click()
    time.sleep(5)
except Exception as e:
    print(f"Failed to click the Post button: {e}")


# Close the browser
driver.quit()