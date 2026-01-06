from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from src.utils.logger import log_info, log_error, log_success
from src.utils.helpers import random_delay
import config.settings as settings

class KemnakerAuth:
    """Handle Kemnaker authentication"""
    
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, settings.BROWSER_TIMEOUT)
    
    def login(self, nik=None, password=None):
        """
        Login to Kemnaker account
        
        Args:
            nik (str): Login NIK (optional, uses config if not provided)
            password (str): Login password (optional, uses config if not provided)
            
        Returns:
            bool: True if login successful, False otherwise
        """
        try:
            # Use provided credentials or fall back to config
            nik = nik or settings.KEMNAKER_NIK
            password = password or settings.KEMNAKER_PASSWORD
            
            log_info(f"Navigating to login page: {settings.LOGIN_URL}")
            self.driver.get(settings.LOGIN_URL)
            random_delay(2, 4)
            
            # Wait for NIK/username input (based on actual HTML structure)
            # HTML: <input type="text" name="username" id="username" placeholder="Masukkan email atau nomor handphone">
            log_info("Waiting for username/NIK input field...")
            nik_input_selectors = [
                (By.ID, "username"),
                (By.NAME, "username"),
                (By.CSS_SELECTOR, "input[name='username']"),
            ]
            
            nik_input = None
            for selector_type, selector_value in nik_input_selectors:
                try:
                    nik_input = self.wait.until(
                        EC.presence_of_element_located((selector_type, selector_value))
                    )
                    break
                except:
                    continue
            
            if not nik_input:
                log_error("Could not find NIK/username input field")
                return False
            
            log_info("Found username input field")
            
            # Input NIK
            log_info(f"Entering NIK: {nik}")
            nik_input.clear()
            nik_input.send_keys(nik)
            random_delay(1, 2)
            
            # Wait for password input (based on actual HTML structure)
            # HTML: <input type="password" class="form-control" id="password" placeholder="Masukkan password">
            log_info("Entering password...")
            password_selectors = [
                (By.ID, "password"),
                (By.CSS_SELECTOR, "input[type='password']"),
                (By.CSS_SELECTOR, "input.form-control[type='password']"),
            ]
            
            password_input = None
            for selector_type, selector_value in password_selectors:
                try:
                    password_input = self.wait.until(
                        EC.presence_of_element_located((selector_type, selector_value))
                    )
                    break
                except:
                    continue
            
            if not password_input:
                log_error("Could not find password input field")
                return False
            
            # Input password
            password_input.clear()
            password_input.send_keys(password)
            random_delay(1, 2)
            
            # Find and click login button (button with text "Masuk")
            # HTML: <button type="submit" class="btn btn-block btn-primary">Masuk</button>
            log_info("Clicking login button...")
            
            # Try multiple approaches to click the button
            login_button_selectors = [
                # Most specific - exact HTML match
                (By.CSS_SELECTOR, "button[type='submit'].btn-primary"),
                (By.XPATH, "//button[@type='submit' and contains(@class, 'btn-primary')]"),
                # Text-based match
                (By.XPATH, "//button[@type='submit' and contains(text(), 'Masuk')]"),
                (By.XPATH, "//button[contains(text(), 'Masuk')]"),
                # Generic fallback
                (By.XPATH, "//button[@type='submit']"),
                (By.CSS_SELECTOR, "button[type='submit']"),
            ]
            
            login_button = None
            for selector_type, selector_value in login_button_selectors:
                try:
                    login_button = self.wait.until(
                        EC.element_to_be_clickable((selector_type, selector_value))
                    )
                    log_info(f"Found login button using: {selector_value}")
                    break
                except:
                    continue
            
            if not login_button:
                raise Exception("Could not find login button")
            
            # Scroll button into view
            self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", login_button)
            random_delay(0.5, 1)
            
            # Try to click with multiple methods
            try:
                # Method 1: Regular click
                login_button.click()
            except:
                try:
                    # Method 2: JavaScript click
                    log_info("Trying JavaScript click...")
                    self.driver.execute_script("arguments[0].click();", login_button)
                except:
                    # Method 3: Action chains
                    log_info("Trying Action chains click...")
                    from selenium.webdriver.common.action_chains import ActionChains
                    actions = ActionChains(self.driver)
                    actions.move_to_element(login_button).click().perform()
            
            # Wait for redirect (indicates successful login)
            random_delay(3, 5)
            
            # Check if login was successful
            current_url = self.driver.current_url
            
            if "login" not in current_url.lower():
                log_success("Login successful!")
                return True
            else:
                log_error("Login failed - still on login page")
                return False
                
        except Exception as e:
            log_error(f"Login failed with error: {str(e)}")
            return False
    
    def is_logged_in(self):
        """
        Check if user is currently logged in
        
        Returns:
            bool: True if logged in, False otherwise
        """
        try:
            current_url = self.driver.current_url
            return "login" not in current_url.lower()
        except:
            return False
