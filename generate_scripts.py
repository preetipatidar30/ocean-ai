import os
import subprocess
import sys

# 1. Project folder where the script will be saved
project_dir = r"C:\Users\Preeti Patidar\Desktop\ocean_ai\generate_scripts"
os.makedirs(project_dir, exist_ok=True)

# 2. Name of the new Selenium test file
filename = "tc-101.py"
filepath = os.path.join(project_dir, filename)

# 3. Your Selenium code as a string
selenium_code = r'''
from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()
driver.get("file://C:/Users/Preeti Patidar/Desktop/ocean_ai/checkout.html")

# Example actions
time.sleep(2)
driver.find_element(By.ID, "pay").click()
time.sleep(2)
driver.quit()
'''

# 4. Write the Selenium code to the new file
with open(filepath, "w", encoding="utf-8") as f:
    f.write(selenium_code)

print(f"Selenium script has been created at: {filepath}")

# 5. Automatically run the generated script
# Use the same Python executable that runs this script
subprocess.run([sys.executable, filepath])
