from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from src.utils.logger import log_info, log_error, log_success
from src.utils.helpers import random_delay
import config.settings as settings

class Navigator:
    """Handle navigation between pages"""
    
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, settings.BROWSER_TIMEOUT)
    
    def go_to_profile(self):
        """
        Navigate to profile page
        
        Returns:
            bool: True if navigation successful
        """
        try:
            log_info(f"Navigating to profile page: {settings.PROFILE_URL}")
            self.driver.get(settings.PROFILE_URL)
            random_delay(2, 3)
            
            # Wait for page to load
            self.wait.until(
                EC.presence_of_element_located((By.TAG_NAME, "body"))
            )
            
            log_success("Successfully navigated to profile page")
            return True
            
        except Exception as e:
            log_error(f"Failed to navigate to profile: {str(e)}")
            return False
    
    def click_lapor_aktivitas(self):
        """
        Click 'Lapor Aktivitas Magang' button on profile page
        
        Returns:
            bool: True if click successful and redirected to dashboard
        """
        try:
            log_info("Looking for 'Lapor Aktivitas Magang' button on profile page...")
            
            # Based on actual HTML structure from profile_dashboard.html
            # HTML: <button class="v-btn v-btn--elevated v-theme--light bg-success ...">
            #         <span class="v-btn__content">Lapor Aktivitas Magang</span>
            #       </button>
            button_selectors = [
                # Most specific - exact match from profile dashboard
                (By.XPATH, "//button[contains(@class, 'bg-success')]//span[@class='v-btn__content' and contains(text(), 'Lapor Aktivitas Magang')]"),
                (By.XPATH, "//button[contains(@class, 'v-btn')]//span[contains(text(), 'Lapor Aktivitas Magang')]"),
                # Alternative - find button by its content span
                (By.XPATH, "//span[contains(text(), 'Lapor Aktivitas Magang')]/ancestor::button"),
                # For modal/dialog in isi_laporan.html (after clicking the button above)
                (By.XPATH, "//span[contains(text(), 'Tambah Laporan Harian')]/ancestor::button"),
                # Generic fallbacks
                (By.XPATH, "//button[.//span[contains(text(), 'Lapor Aktivitas')]]"),
                (By.XPATH, "//*[contains(text(), 'Lapor') and contains(text(), 'Aktivitas')]"),
            ]
            
            button = None
            for selector_type, selector_value in button_selectors:
                try:
                    button = self.wait.until(
                        EC.element_to_be_clickable((selector_type, selector_value))
                    )
                    log_info(f"Found button using selector: {selector_value[:80]}...")
                    break
                except:
                    continue
            
            if not button:
                log_error("Could not find 'Lapor Aktivitas' button")
                return False
            
            # Click the button
            log_info("Clicking 'Lapor Aktivitas' button...")
            button.click()
            random_delay(3, 5)
            
            # Wait for redirect to dashboard
            log_info("Waiting for redirect to dashboard...")
            self.wait.until(
                lambda driver: "monev.maganghub.kemnaker.go.id" in driver.current_url
            )
            
            log_success(f"Successfully redirected to dashboard: {self.driver.current_url}")
            return True
            
        except Exception as e:
            log_error(f"Failed to click 'Lapor Aktivitas' button: {str(e)}")
            return False
    
    def go_to_dashboard(self):
        """
        Navigate directly to dashboard (alternative method)
        
        Returns:
            bool: True if navigation successful
        """
        try:
            log_info(f"Navigating directly to dashboard: {settings.DASHBOARD_URL}")
            self.driver.get(settings.DASHBOARD_URL)
            random_delay(2, 3)
            
            self.wait.until(
                EC.presence_of_element_located((By.TAG_NAME, "body"))
            )
            
            log_success("Successfully navigated to dashboard")
            return True
            
        except Exception as e:
            log_error(f"Failed to navigate to dashboard: {str(e)}")
            return False
