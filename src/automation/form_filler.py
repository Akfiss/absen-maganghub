from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select
from selenium.webdriver.common.keys import Keys
from src.utils.logger import log_info, log_error, log_success, log_warning
from src.utils.helpers import random_delay, validate_text_length
import config.settings as settings

class FormFiller:
    """Handle form filling on the absensi page"""
    
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, settings.BROWSER_TIMEOUT)
    
    def select_kehadiran(self, kehadiran=None):
        """
        Select kehadiran option from Vue.js dropdown
        
        Args:
            kehadiran (str): 'Hadir', 'Tidak Hadir dengan keterangan', or 'Tidak hadir tanpa keterangan'
            
        Returns:
            bool: True if selection successful
        """
        try:
            kehadiran = kehadiran or settings.DEFAULT_KEHADIRAN
            log_info(f"Selecting kehadiran: {kehadiran}")
            
            # Wait for Vue.js select component
            dropdown_selectors = [
                (By.XPATH, "//div[contains(@class, 'v-select')]"),
                (By.XPATH, "//div[contains(@class, 'v-select__selection')]"),
            ]
            
            dropdown = None
            for selector_type, selector_value in dropdown_selectors:
                try:
                    dropdown = self.wait.until(
                        EC.element_to_be_clickable((selector_type, selector_value))
                    )
                    break
                except:
                    continue
            
            if not dropdown:
                log_error("Could not find kehadiran dropdown")
                return False
            
            # Click to open dropdown
            log_info("Opening kehadiran dropdown...")
            dropdown.click()
            random_delay(1, 2)
            
            # Wait for dropdown menu to appear and select option
            log_info(f"Looking for option: {kehadiran}")
            option_selectors = [
                (By.XPATH, f"//div[contains(@class, 'v-list-item')]//span[contains(text(), '{kehadiran}')]"),
                (By.XPATH, f"//div[@role='listbox']//div[contains(text(), '{kehadiran}')]"),
                (By.XPATH, f"//*[contains(@class, 'v-list-item') and contains(., '{kehadiran}')]"),
                (By.XPATH, f"//*[@role='option' and contains(., '{kehadiran}')]"),
            ]
            
            option = None
            for selector_type, selector_value in option_selectors:
                try:
                    option = self.wait.until(
                        EC.element_to_be_clickable((selector_type, selector_value))
                    )
                    log_info(f"Found option using: {selector_value[:60]}...")
                    break
                except:
                    continue
            
            if not option:
                log_error(f"Could not find option: {kehadiran}")
                return False
            
            option.click()
            random_delay(1, 2)
            log_success(f"Selected kehadiran: {kehadiran}")
            return True
            
        except Exception as e:
            log_error(f"Failed to select kehadiran: {str(e)}")
            return False
    
    def fill_uraian_aktivitas(self, text):
        """
        Fill 'Uraian Aktivitas' text field
        
        Args:
            text (str): Activity description (min 100 characters)
            
        Returns:
            bool: True if fill successful
        """
        try:
            if not validate_text_length(text, 100):
                log_warning(f"Uraian aktivitas too short: {len(text)} characters (min 100)")
            
            log_info("Filling 'Uraian Aktivitas'...")
            
            # HTML: <textarea class="v-field__input" placeholder="Tulis uraian aktivitas minimal 100 karakter" ...></textarea>
            field_selectors = [
                # Most specific - exact placeholder match
                (By.CSS_SELECTOR, "textarea[placeholder='Tulis uraian aktivitas minimal 100 karakter']"),
                # Partial match for placeholder
                (By.XPATH, "//textarea[contains(@placeholder, 'Tulis uraian aktivitas')]"),
                (By.XPATH, "//textarea[contains(@placeholder, 'uraian aktivitas')]"),
            ]
            
            field = self._find_and_fill_field(field_selectors, text, "Uraian Aktivitas")
            return field is not None
            
        except Exception as e:
            log_error(f"Failed to fill uraian aktivitas: {str(e)}")
            return False
    
    def fill_pembelajaran(self, text):
        """
        Fill 'Pembelajaran yang Diperoleh' text field
        
        Args:
            text (str): Learning description (min 100 characters)
            
        Returns:
            bool: True if fill successful
        """
        try:
            if not validate_text_length(text, 100):
                log_warning(f"Pembelajaran too short: {len(text)} characters (min 100)")
            
            log_info("Filling 'Pembelajaran yang Diperoleh'...")
            
            # HTML: <textarea class="v-field__input" placeholder="Tulis ilmu/pembelajaran yang diperoleh minimal 100 karakter" ...></textarea>
            field_selectors = [
                # Most specific - exact placeholder match
                (By.CSS_SELECTOR, "textarea[placeholder='Tulis ilmu/pembelajaran yang diperoleh minimal 100 karakter']"),
                # Partial match for placeholder
                (By.XPATH, "//textarea[contains(@placeholder, 'Tulis ilmu/pembelajaran')]"),
                (By.XPATH, "//textarea[contains(@placeholder, 'pembelajaran yang diperoleh')]"),
            ]
            
            field = self._find_and_fill_field(field_selectors, text, "Pembelajaran")
            return field is not None
            
        except Exception as e:
            log_error(f"Failed to fill pembelajaran: {str(e)}")
            return False
    
    def fill_kendala(self, text):
        """
        Fill 'Kendala yang Dialami' text field
        
        Args:
            text (str): Obstacles description (min 100 characters)
            
        Returns:
            bool: True if fill successful
        """
        try:
            if not validate_text_length(text, 100):
                log_warning(f"Kendala too short: {len(text)} characters (min 100)")
            
            log_info("Filling 'Kendala yang Dialami'...")
            
            # HTML: <textarea class="v-field__input" placeholder="Tulis kendala/hambatan yang dialami minimal 100 karakter" ...></textarea>
            field_selectors = [
                # Most specific - exact placeholder match
                (By.CSS_SELECTOR, "textarea[placeholder='Tulis kendala/hambatan yang dialami minimal 100 karakter']"),
                # Partial match for placeholder
                (By.XPATH, "//textarea[contains(@placeholder, 'Tulis kendala/hambatan')]"),
                (By.XPATH, "//textarea[contains(@placeholder, 'kendala yang dialami')]"),
            ]
            
            field = self._find_and_fill_field(field_selectors, text, "Kendala")
            return field is not None
            
        except Exception as e:
            log_error(f"Failed to fill kendala: {str(e)}")
            return False
    
    def check_confirmation_checkbox(self):
        """
        Check the confirmation checkbox
        
        Returns:
            bool: True if checkbox checked successfully
        """
        try:
            log_info("Checking confirmation checkbox...")
            
            # HTML: <input type="checkbox" aria-label="Saya menyatakan telah meninjau dan memastikan isian laporan ini sudah benar" ... />
            checkbox_selectors = [
                # Most specific - aria-label match
                (By.CSS_SELECTOR, "input[type='checkbox'][aria-label*='Saya menyatakan telah meninjau']"),
                # XPath with aria-label
                (By.XPATH, "//input[@type='checkbox' and contains(@aria-label, 'Saya menyatakan')]"),
                # Generic checkbox (last resort)
                (By.XPATH, "//input[@type='checkbox']"),
            ]
            
            checkbox = None
            for selector_type, selector_value in checkbox_selectors:
                try:
                    checkbox = self.wait.until(
                        EC.presence_of_element_located((selector_type, selector_value))
                    )
                    break
                except:
                    continue
            
            if not checkbox:
                log_error("Could not find confirmation checkbox")
                return False
            
            # Check if already checked
            if not checkbox.is_selected():
                # Sometimes need to click parent label instead
                try:
                    checkbox.click()
                    random_delay(0.5, 1)
                except:
                    # Try clicking parent element or associated label
                    try:
                        parent = checkbox.find_element(By.XPATH, "..")
                        parent.click()
                        random_delay(0.5, 1)
                    except:
                        log_error("Could not click checkbox or its parent")
                        return False
            
            # Verify checkbox is checked
            if checkbox.is_selected():
                log_success("Confirmation checkbox checked")
                return True
            else:
                log_error("Checkbox not checked after click attempt")
                return False
            
        except Exception as e:
            log_error(f"Failed to check confirmation checkbox: {str(e)}")
            return False
    
    def submit_form(self, require_confirmation=True):
        """
        Submit the form with optional user confirmation
        
        Args:
            require_confirmation (bool): Ask for user confirmation before submitting
            
        Returns:
            bool: True if submission successful
        """
        try:
            # User confirmation
            if require_confirmation:
                log_info("\n" + "=" * 60)
                log_info("KONFIRMASI SEBELUM MENGIRIM LAPORAN")
                log_info("=" * 60)
                print("\nForm sudah terisi. Silakan cek browser untuk memastikan data benar.")
                print("\nApakah Anda ingin mengirim laporan ini? (Y/N)")
                
                while True:
                    confirmation = input("Masukkan pilihan (Y/N): ").strip().upper()
                    if confirmation in ['Y', 'N']:
                        break
                    print("Input tidak valid. Masukkan Y atau N.")
                
                if confirmation == 'N':
                    log_info("Pengiriman laporan dibatalkan oleh user")
                    print("\nLaporan tidak dikirim. Browser akan tetap terbuka.")
                    print("Tekan Enter untuk menutup browser...")
                    input()
                    return False
                
                log_info("User mengkonfirmasi pengiriman laporan")
            
            log_info("Submitting form...")
            
            # HTML: <button class="v-btn ... bg-black" disabled=""><span class="v-btn__content">Simpan dan Kirim</span></button>
            # Note: Button starts disabled and becomes enabled after form is filled
            submit_selectors = [
                # Most specific - matches the span inside button
                (By.XPATH, "//button[.//span[contains(text(), 'Simpan dan Kirim')]]"),
                # Alternative - button with class containing text
                (By.XPATH, "//button[contains(@class, 'v-btn')]//span[contains(text(), 'Simpan dan Kirim')]/ancestor::button"),
                # Fallback options
                (By.XPATH, "//button[contains(., 'Simpan dan Kirim')]"),
                (By.XPATH, "//button[contains(@class, 'v-btn') and contains(., 'Simpan')]"),
            ]
            
            submit_button = None
            for selector_type, selector_value in submit_selectors:
                try:
                    submit_button = self.wait.until(
                        EC.element_to_be_clickable((selector_type, selector_value))
                    )
                    break
                except:
                    continue
            
            if not submit_button:
                log_error("Could not find submit button")
                return False
            
            submit_button.click()
            random_delay(3, 5)
            
            log_success("Form submitted successfully")
            return True
            
        except Exception as e:
            log_error(f"Failed to submit form: {str(e)}")
            return False
    
    def _find_and_fill_field(self, selectors, text, field_name):
        """
        Helper method to find and fill a text field
        
        Args:
            selectors (list): List of (By, selector) tuples
            text (str): Text to fill
            field_name (str): Field name for logging
            
        Returns:
            WebElement: The field element if found and filled, None otherwise
        """
        field = None
        for selector_type, selector_value in selectors:
            try:
                field = self.wait.until(
                    EC.presence_of_element_located((selector_type, selector_value))
                )
                break
            except:
                continue
        
        if not field:
            log_error(f"Could not find {field_name} field")
            return None
        
        # Clear and fill
        field.clear()
        field.send_keys(text)
        random_delay(1, 2)
        
        log_success(f"Filled {field_name} ({len(text)} characters)")
        return field
    
    def fill_complete_form(self, uraian, pembelajaran, kendala, kehadiran=None, skip_kehadiran=True):
        """
        Fill all form fields at once
        
        Args:
            uraian (str): Activity description
            pembelajaran (str): Learning description
            kendala (str): Obstacles description
            kehadiran (str): Attendance status (optional)
            skip_kehadiran (bool): Skip kehadiran selection (default True, because default is "Hadir")
            
        Returns:
            bool: True if all fields filled successfully
        """
        try:
            log_info("Starting to fill complete form...")
            
            # Select kehadiran (skip if default is already "Hadir")
            if not skip_kehadiran:
                if not self.select_kehadiran(kehadiran):
                    return False
            else:
                log_info("Skipping kehadiran selection (default is already 'Hadir')")
            
            # Fill all text fields
            if not self.fill_uraian_aktivitas(uraian):
                return False
            
            if not self.fill_pembelajaran(pembelajaran):
                return False
            
            if not self.fill_kendala(kendala):
                return False
            
            # Check confirmation
            if not self.check_confirmation_checkbox():
                return False
            
            log_success("All form fields filled successfully")
            return True
            
        except Exception as e:
            log_error(f"Failed to fill complete form: {str(e)}")
            return False
