import os
import subprocess
import sys

# 1. Project folder where the script will be saved
project_dir = r"C:\Users\Preeti Patidar\Desktop\ocean_ai\generate_scripts"
os.makedirs(project_dir, exist_ok=True)

# 2. Name of the new Selenium test file
filename = "tc-101.py"
filepath = os.path.join(project_dir, filename)

# 3. Updated Selenium code with 10-second wait
selenium_code = r'''
from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()

# Open the HTML page immediately
driver.get("file://C:/Users/Preeti Patidar/Desktop/ocean_ai/checkout.html")

# Hold the page for 10 seconds before any action
print("Holding the page for 10 seconds...")
time.sleep(10)

# Perform the payment action
print("Clicking PAY button...")
driver.find_element(By.ID, "pay").click()

# Hold for 3 more seconds before closing
time.sleep(3)

driver.quit()
'''

# 4. Write the Selenium code to the new file
with open(filepath, "w", encoding="utf-8") as f:
    f.write(selenium_code)

print(f"Selenium script has been created at: {filepath}")

# 5. Automatically run the generated script
subprocess.run([sys.executable, filepath])
