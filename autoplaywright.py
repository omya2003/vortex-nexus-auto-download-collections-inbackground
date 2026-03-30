import time
import sys
import os
from playwright.sync_api import sync_playwright

# --- CONFIGURATION ---
# The port must match the one used when launching Vortex
DEBUG_PORT = 9222
# Target button text (Vortex uses different labels depending on version/language)
TARGET_LABELS = ["Slow Download", "Download manually", "Download"]
# Interval between checks (seconds)
CHECK_INTERVAL = 2
# ---------------------

def run_vortex_automator():
    print("🚀 Initializing Vortex Background Automator...")
    print(f"📡 Attempting to connect to Vortex on port {DEBUG_PORT}...")
    
    with sync_playwright() as p:
        try:
            # Connect to the running Vortex instance via CDP
            browser = p.chromium.connect_over_cdp(f"http://localhost:{DEBUG_PORT}")
            print("✅ Connected to Vortex process.")
            
            # Vortex is an Electron app, so we look for the main context/page
            if not browser.contexts:
                print("❌ No browser contexts found. Is Vortex fully loaded?")
                return
                
            context = browser.contexts[0]
            page = context.pages[0]
            print(f"📄 Attached to page: {page.title()}")
            print("🔍 Monitoring for download buttons...")

            while True:
                found = False
                for label in TARGET_LABELS:
                    # We use get_by_text with exact=False to be flexible
                    # .click() via CDP does NOT move the system mouse cursor
                    button = page.get_by_text(label, exact=False)
                    
                    if button.is_visible():
                        print(f"[{time.strftime('%H:%M:%S')}] ✨ Found '{label}' button. Triggering background click...")
                        try:
                            button.click(force=True, timeout=5000)
                            print("✅ Click sent successfully.")
                            # Wait longer after a click to let the UI update
                            time.sleep(8)
                            found = True
                            break
                        except Exception as click_err:
                            print(f"⚠️ Click failed: {click_err}")
                
                if not found:
                    # Optional: print heartbeat every 30 seconds
                    if int(time.time()) % 30 < CHECK_INTERVAL:
                        print(f"[{time.strftime('%H:%M:%S')}] 💓 Scanning...")
                
                time.sleep(CHECK_INTERVAL)

        except Exception as e:
            print(f"\n❌ CRITICAL ERROR: {e}")
            print("\nPOSSIBLE FIXES:")
            print(f"1. Ensure Vortex is running with: --remote-debugging-port={DEBUG_PORT}")
            print("2. Close any other Chrome/Electron instances using this port.")
            print("3. Run this script as Administrator if Vortex is elevated.")

if __name__ == "__main__":
    try:
        run_vortex_automator()
    except KeyboardInterrupt:
        print("\n🛑 Automator stopped by user.")
        sys.exit(0)
