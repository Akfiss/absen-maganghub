"""
Optional: Scheduler untuk menjalankan absensi otomatis setiap hari
"""

import schedule
import time
from main import run_absensi
from src.utils.logger import log_info, log_error
from datetime import datetime

def scheduled_job():
    """Job yang akan dijalankan sesuai schedule"""
    log_info(f"\n{'='*60}")
    log_info(f"Running scheduled absensi at {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    log_info(f"{'='*60}\n")
    
    try:
        run_absensi()
    except Exception as e:
        log_error(f"Scheduled job failed: {str(e)}")

def main():
    """Setup scheduler"""
    
    # Konfigurasi waktu eksekusi (ubah sesuai kebutuhan)
    SCHEDULE_TIME = "08:00"  # Format 24 jam (HH:MM)
    
    log_info(f"Absensi Scheduler Started")
    log_info(f"Will run daily at {SCHEDULE_TIME}")
    log_info(f"Press Ctrl+C to stop\n")
    
    # Schedule job
    schedule.every().day.at(SCHEDULE_TIME).do(scheduled_job)
    
    # Opsi tambahan: Jalankan sekarang juga
    # scheduled_job()
    
    # Keep running
    try:
        while True:
            schedule.run_pending()
            time.sleep(60)  # Check every minute
    except KeyboardInterrupt:
        log_info("\nScheduler stopped by user")

if __name__ == "__main__":
    main()
