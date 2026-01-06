"""
Kemnaker Absensi Automation
Automated daily attendance reporting for Magang Kemnaker using Selenium and Google Gemini AI
"""

import sys
from src.utils.browser import create_driver
from src.utils.logger import log_info, log_error, log_success
from src.auth.login import KemnakerAuth
from src.automation.navigator import Navigator
from src.automation.date_selector import DateSelector
from src.automation.form_filler import FormFiller
from src.ai.gemini_generator import GeminiGenerator
import config.settings as settings

def run_absensi(custom_context=None):
    """
    Main function to run the absensi automation
    
    Args:
        custom_context (dict): Optional custom context for AI generation
                              Keys: 'uraian', 'pembelajaran', 'kendala'
    
    Returns:
        bool: True if absensi successful, False otherwise
    """
    driver = None
    
    try:
        log_info("=" * 60)
        log_info("Starting Kemnaker Absensi Automation")
        log_info("=" * 60)
        
        # Validate configuration
        settings.validate_config()
        
        # Initialize browser
        driver = create_driver(headless=settings.HEADLESS_MODE)
        
        # Initialize components
        auth = KemnakerAuth(driver)
        navigator = Navigator(driver)
        date_selector = DateSelector(driver)
        form_filler = FormFiller(driver)
        gemini = GeminiGenerator()
        
        # Step 1: Login
        log_info("\n[STEP 1] Logging in...")
        if not auth.login():
            raise Exception("Login failed")
        
        # Step 2: Navigate directly to dashboard (skip profile page and button clicking)
        # After login, directly go to: https://monev.maganghub.kemnaker.go.id/dashboard
        log_info("\n[STEP 2] Navigating directly to dashboard...")
        if not navigator.go_to_dashboard():
            raise Exception("Failed to navigate to dashboard")
        
        # Step 3: Select today's date from calendar (in isi_laporan.html)
        # Calendar shows dates, click on today (tanggal 6 Januari)
        log_info("\n[STEP 3] Selecting today's date from calendar (6 Januari)...")
        if not date_selector.find_and_click_today():
            raise Exception("Failed to select today's date")
        
        # Step 4: Generate content with Gemini AI based on user's context
        log_info("\n[STEP 4] Generating content with Gemini AI...")
        
        context_uraian = custom_context.get('uraian') if custom_context else None
        context_pembelajaran = custom_context.get('pembelajaran') if custom_context else None
        context_kendala = custom_context.get('kendala') if custom_context else None
        
        content = gemini.generate_all_content(
            context_uraian=context_uraian,
            context_pembelajaran=context_pembelajaran,
            context_kendala=context_kendala
        )
        
        log_info(f"\nGenerated Content Preview:")
        log_info(f"- Uraian: {content['uraian'][:50]}... ({len(content['uraian'])} chars)")
        log_info(f"- Pembelajaran: {content['pembelajaran'][:50]}... ({len(content['pembelajaran'])} chars)")
        log_info(f"- Kendala: {content['kendala'][:50]}... ({len(content['kendala'])} chars)")
        
        # Step 5: Fill the form fields (Uraian, Pembelajaran, Kendala, Checkbox)
        log_info("\n[STEP 5] Filling form fields...")
        log_info("- Uraian Aktivitas")
        log_info("- Pembelajaran yang Diperoleh")
        log_info("- Kendala yang Dialami")
        log_info("- Checkbox Pernyataan")
        if not form_filler.fill_complete_form(
            uraian=content['uraian'],
            pembelajaran=content['pembelajaran'],
            kendala=content['kendala'],
            skip_kehadiran=True  # Skip dropdown karena default sudah 'Hadir'
        ):
            raise Exception("Failed to fill form")
        
        # Step 6: Submit the form (dengan konfirmasi Y/N)
        log_info("\n[STEP 6] Submitting form (dengan konfirmasi)...")
        if not form_filler.submit_form(require_confirmation=True):
            log_info("Form submission cancelled by user or failed")
            log_info("Browser will remain open for manual inspection")
            input("\nPress Enter to close browser...")
            return False
        
        # Success - keep browser open for user inspection
        log_info("\n" + "=" * 60)
        log_success("Form submitted successfully!")
        log_info("=" * 60)
        log_info("\nBrowser akan tetap terbuka untuk Anda cek laporan.")
        log_info("Silakan periksa apakah laporan sudah terkirim dengan benar.")
        log_info("\nTekan Enter untuk menutup browser...")
        input()
        
        return True
        
    except Exception as e:
        log_error(f"\n{'=' * 60}")
        log_error(f"Absensi failed: {str(e)}")
        log_error("=" * 60)
        return False
        
    finally:
        # Close browser
        if driver:
            log_info("\nClosing browser...")
            try:
                driver.quit()
                log_info("Browser closed")
            except:
                pass

def main():
    """Entry point"""
    try:
        log_info("\n" + "=" * 60)
        log_info("KEMNAKER ABSENSI AUTOMATION")
        log_info("=" * 60 + "\n")
        
        # Get context from user input
        log_info("Silakan masukkan konteks untuk laporan hari ini:")
        log_info("(Konteks akan dilengkapi otomatis oleh Gemini AI)\n")
        
        print("1. Uraian Aktivitas")
        print("   Contoh: Mengerjakan analisis database, Belajar framework baru, dll")
        uraian_context = input("   Masukkan konteks: ").strip()
        if not uraian_context:
            uraian_context = settings.CONTEXT_URAIAN
            log_info(f"   Menggunakan default: {uraian_context}")
        
        print("\n2. Pembelajaran yang Diperoleh")
        print("   Contoh: Memahami konsep API, Belajar design pattern, dll")
        pembelajaran_context = input("   Masukkan konteks: ").strip()
        if not pembelajaran_context:
            pembelajaran_context = settings.CONTEXT_PEMBELAJARAN
            log_info(f"   Menggunakan default: {pembelajaran_context}")
        
        print("\n3. Kendala yang Dialami")
        print("   Contoh: Tidak ada kendala, Kesulitan memahami dokumentasi, dll")
        kendala_context = input("   Masukkan konteks: ").strip()
        if not kendala_context:
            kendala_context = settings.CONTEXT_KENDALA
            log_info(f"   Menggunakan default: {kendala_context}")
        
        # Create context dictionary
        custom_context = {
            'uraian': uraian_context,
            'pembelajaran': pembelajaran_context,
            'kendala': kendala_context
        }
        
        print("\n" + "=" * 60)
        log_info("Memulai proses absensi otomatis...")
        print("=" * 60 + "\n")
        
        # Run absensi
        success = run_absensi(custom_context)
        
        # Exit with appropriate code
        sys.exit(0 if success else 1)
        
    except KeyboardInterrupt:
        log_info("\n\nAbsensi cancelled by user")
        sys.exit(1)
    except Exception as e:
        log_error(f"\nUnexpected error: {str(e)}")
        sys.exit(1)

if __name__ == "__main__":
    main()
