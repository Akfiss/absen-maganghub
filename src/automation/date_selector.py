from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select
from src.utils.logger import log_info, log_error, log_success, log_warning
from src.utils.helpers import random_delay, get_today_day
import config.settings as settings

class DateSelector:
    """Handle date selection on the dashboard"""
    
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, settings.BROWSER_TIMEOUT)
    
    def find_and_click_today(self):
        """
        Find and click today's date that is available for filling
        
        Returns:
            bool: True if date found and clicked, False otherwise
        """
        try:
            today = get_today_day()
            log_info(f"Looking for today's date: {today}")
            
            # Wait for calendar/date elements to load
            random_delay(2, 3)
            
            # Based on actual HTML structure from the website
            # HTML: <td class="text-center clickable-day today-highlight"><span>6</span></td>
            date_selectors = [
                # Today's date with highlight (most specific and reliable)
                (By.CSS_SELECTOR, "td.clickable-day.today-highlight"),
                # XPath alternative for today-highlight
                (By.XPATH, "//td[contains(@class, 'clickable-day') and contains(@class, 'today-highlight')]"),
                # Clickable date with specific day number
                (By.XPATH, f"//td[contains(@class, 'clickable-day') and not(contains(@class, 'unclickable-day'))]//span[text()='{today}']"),
                # Parent td of clickable span
                (By.XPATH, f"//td[contains(@class, 'clickable-day')]//span[text()='{today}']/parent::td"),
            ]
            
            date_element = None
            for selector_type, selector_value in date_selectors:
                try:
                    date_element = self.wait.until(
                        EC.element_to_be_clickable((selector_type, selector_value))
                    )
                    log_info(f"Found today's date using selector: {selector_value[:80]}...")
                    break
                except:
                    continue
            
            if not date_element:
                log_error(f"Could not find clickable date for today ({today})")
                return False
            
            # Click the date
            log_info(f"Clicking date {today}...")
            date_element.click()
            random_delay(2, 3)
            
            log_success(f"Successfully clicked date {today}")
            return True
            
        except Exception as e:
            log_error(f"Failed to select today's date: {str(e)}")
            return False
    
    def is_date_available(self):
        """
        Check if today's date is available for filling
        
        Returns:
            bool: True if date is available, False otherwise
        """
        try:
            today = get_today_day()
            
            # Check if date exists and is not disabled
            available_dates = self.driver.find_elements(
                By.XPATH, 
                f"//*[text()='{today}' and not(contains(@class, 'disabled')) and not(@disabled)]"
            )
            
            return len(available_dates) > 0
            
        except:
            return False
