from datetime import datetime
import time
import random
import os

def get_today_date():
    """Get today's date in format DD/MM/YYYY"""
    return datetime.now().strftime("%d/%m/%Y")

def get_today_day():
    """Get today's day number"""
    return datetime.now().day

def random_delay(min_seconds=1, max_seconds=3):
    """Add random delay to simulate human behavior"""
    time.sleep(random.uniform(min_seconds, max_seconds))

def take_screenshot(driver, filename):
    """Take screenshot for debugging"""
    try:
        if not os.path.exists("screenshots"):
            os.makedirs("screenshots")
        
        screenshot_path = f"screenshots/{filename}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.png"
        driver.save_screenshot(screenshot_path)
        return screenshot_path
    except Exception as e:
        return None

def validate_text_length(text, min_length=100):
    """Validate if text meets minimum length requirement"""
    return len(text.strip()) >= min_length
