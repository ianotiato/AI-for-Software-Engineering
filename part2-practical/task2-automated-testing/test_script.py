Task 2: Automated Testing with AI
Selenium test script for login page automation
"""

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time
import unittest

class LoginPageTest(unittest.TestCase):

    def setUp(self):
        self.driver = webdriver.Chrome()
        self.driver.get("https://example.com/login")
        self.wait = WebDriverWait(self.driver, 10)

    def test_valid_login(self):
        """Test login with valid credentials"""
        username_field = self.wait.until(
            EC.presence_of_element_located((By.ID, "username")))
        password_field = self.driver.find_element(By.ID, "password")
        login_button = self.driver.find_element(By.ID, "login-btn")

        username_field.send_keys("valid_user@example.com")
        password_field.send_keys("correct_password")
        login_button.click()

        # Verify successful login
        success_element = self.wait.until(
            EC.presence_of_element_located((By.ID, "dashboard")))
        self.assertIsNotNone(
            success_element, "Login with valid credentials failed")

    def test_invalid_login(self):
        """Test login with invalid credentials"""
        username_field = self.wait.until(EC.presence_of_element_located((By.ID, "username")))
        password_field = self.driver.find_element(By.ID, "password")
        login_button = self.driver.find_element(By.ID, "login-btn")
        
        username_field.send_keys("invalid_user@example.com")
        password_field.send_keys("wrong_password")
        login_button.click()
        
        # Verify error message
        error_message = self.wait.until(EC.presence_of_element_located((By.ID, "error-message")))
        self.assertIn("Invalid credentials", error_message.text)
    
    def tearDown(self):
        self.driver.quit()

if __name__ == "__main__":
    # Run tests
    unittest.main(verbosity=2)
