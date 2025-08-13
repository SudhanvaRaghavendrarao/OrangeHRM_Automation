from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import random
import time

#  Setup 
driver = webdriver.Chrome()
driver.maximize_window()
wait = WebDriverWait(driver, 10)

# Force ASCII-safe output
import sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

#Step 1: Open website
driver.get("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")

#  Step 2: Login 
wait.until(EC.visibility_of_element_located((By.XPATH, "//input[@placeholder='Username']"))).send_keys("Admin")
wait.until(EC.visibility_of_element_located((By.XPATH, "//input[@placeholder='Password']"))).send_keys("admin123")
wait.until(EC.element_to_be_clickable((By.XPATH, "//button[normalize-space()='Login']"))).click()

# Step 3: Navigate to PIM 
wait.until(EC.presence_of_element_located((By.XPATH, "//aside")))
pim_menu = wait.until(EC.element_to_be_clickable((By.XPATH, "//span[normalize-space()='PIM']")))
pim_menu.click()

#  Random Names 
first_names = ["Aarav", "Ishita", "Rajesh", "Neha", "Suresh", "Ananya", "Kunal", "Priya"]
last_names = ["Sharma", "Patel", "Reddy", "Gupta", "Menon", "Iyer", "Chopra"]

#  Add Multiple Employees 
for i in range(5):
    # Click Add Employee
    wait.until(EC.element_to_be_clickable((By.XPATH, "//a[normalize-space()='Add Employee']"))).click()

    # Enter First Name
    fname = random.choice(first_names)
    lname = random.choice(last_names)
    first_name_field = wait.until(EC.visibility_of_element_located((By.XPATH, "//input[@placeholder='First Name']")))
    first_name_field.clear()
    first_name_field.send_keys(fname)

    # Enter Last Name
    last_name_field = wait.until(EC.visibility_of_element_located((By.XPATH, "//input[@placeholder='Last Name']")))
    last_name_field.clear()
    last_name_field.send_keys(lname)

    # Enter Unique Employee ID
    emp_id_field = wait.until(EC.element_to_be_clickable((By.XPATH, "//label[text()='Employee Id']/following::input[1]")))
    emp_id_field.clear()
    unique_id = str(random.randint(1000, 9999))
    emp_id_field.send_keys(unique_id)

    # Wait for loader to disappear & click Save
    wait.until(EC.invisibility_of_element_located((By.CLASS_NAME, "oxd-form-loader")))
    save_button = wait.until(EC.element_to_be_clickable((By.XPATH, "//button[normalize-space()='Save']")))
    driver.execute_script("arguments[0].click();", save_button)

    # Capture success message
    try:
        success_msg = wait.until(EC.visibility_of_element_located((By.XPATH, "//div[contains(@class,'oxd-toast-content')]"))).text
        print(f"Employee {fname} {lname} (ID: {unique_id}) -> {success_msg}")
    except:
        print(f"Employee {fname} {lname} (ID: {unique_id}) -> No success message found")

    # Go back to PIM for next entry
    pim_menu = wait.until(EC.element_to_be_clickable((By.XPATH, "//span[normalize-space()='PIM']")))
    pim_menu.click()

#  Step 4: View Employee List 
wait.until(EC.element_to_be_clickable((By.XPATH, "//a[normalize-space()='Employee List']"))).click()

# Wait for table rows
rows = wait.until(EC.presence_of_all_elements_located((By.XPATH, "//div[@class='oxd-table-body']/div")))

#  Step 5: Logout 
wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, ".oxd-userdropdown-name"))).click()
wait.until(EC.element_to_be_clickable((By.XPATH, "//a[normalize-space()='Logout']"))).click()

# Finish
time.sleep(2)
driver.quit()
