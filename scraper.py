

# # # import pandas as pd
# # # import time
# # # from selenium import webdriver
# # # from selenium.webdriver.chrome.service import Service
# # # from selenium.webdriver.common.by import By
# # # from selenium.webdriver.chrome.options import Options
# # # from webdriver_manager.chrome import ChromeDriverManager

# # # # --- CONFIGURATION ---
# # # INPUT_CSV = r"C:\Users\hasna\OneDrive\Documents\linkedin_Scrape\companies(Sheet1).csv"
# # # OUTPUT_CSV = "linkedin_companies_with_logo_full.csv"
# # # URL_COLUMN = "URL"
# # # LINKEDIN_EMAIL = "asimh0596@gmail.com"
# # # LINKEDIN_PASSWORD = "Hamzaasimm@2004"

# # # # --- SELENIUM SETUP ---
# # # options = Options()
# # # options.add_argument("--start-maximized")
# # # options.add_argument("--disable-notifications")
# # # options.add_argument("--disable-gpu")
# # # options.add_argument("--no-sandbox")
# # # options.add_argument("--window-size=1920,1080")

# # # driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)

# # # # --- LOGIN FUNCTION ---
# # # def linkedin_login():
# # #     driver.get("https://www.linkedin.com/login")
# # #     time.sleep(3)

# # #     email_field = driver.find_element(By.ID, "username")
# # #     password_field = driver.find_element(By.ID, "password")

# # #     email_field.send_keys(LINKEDIN_EMAIL)
# # #     password_field.send_keys(LINKEDIN_PASSWORD)
# # #     password_field.submit()

# # #     time.sleep(5)
# # #     print("✅ Logged in successfully!\n")

# # # # --- CHECK LOGO FUNCTION ---
# # # def check_logo_exists(url):
# # #     try:
# # #         driver.get(url)
# # #         time.sleep(5)

# # #         # Try primary selector
# # #         logo = driver.find_elements(By.CSS_SELECTOR, "img.org-top-card-primary-content__logo")
# # #         if len(logo) > 0:
# # #             return 1

# # #         # Try fallback selector
# # #         logo_alt = driver.find_elements(By.CSS_SELECTOR, "div.org-top-card-primary-content__logo-container img")
# # #         if len(logo_alt) > 0:
# # #             return 1

# # #         return 0

# # #     except Exception as e:
# # #         print(f"⚠️ Error checking {url}: {e}")
# # #         return 0


# # # # --- MAIN SCRIPT ---
# # # def main():
# # #     linkedin_login()

# # #     df = pd.read_csv(INPUT_CSV)
# # #     df["has_logo"] = 0

# # #     total = len(df)
# # #     print(f"🔍 Checking {total} company URLs...\n")

# # #     for i, url in enumerate(df[URL_COLUMN]):
# # #         print(f"({i+1}/{total}) Checking {url}")
# # #         df.at[i, "has_logo"] = check_logo_exists(url)

# # #         # Optional: Save progress every 10 URLs (helps if it stops midway)
# # #         if (i + 1) % 10 == 0:
# # #             df.to_csv(OUTPUT_CSV, index=False)
# # #             print(f"💾 Progress saved ({i+1}/{total})")

# # #     df.to_csv(OUTPUT_CSV, index=False)
# # #     print(f"\n✅ Done! Full results saved to '{OUTPUT_CSV}'.")
# # #     driver.quit()


# # # if __name__ == "__main__":
# # #     main()




























# import pandas as pd
# import time
# from selenium import webdriver
# from selenium.webdriver.chrome.service import Service
# from selenium.webdriver.common.by import By
# from selenium.webdriver.chrome.options import Options
# from selenium.webdriver.support.ui import WebDriverWait
# from selenium.webdriver.support import expected_conditions as EC
# from webdriver_manager.chrome import ChromeDriverManager
# import os
# from datetime import datetime

# # --- CONFIGURATION ---
# INPUT_CSV = r"C:\Users\hasna\OneDrive\Documents\linkedin_Scrape\companies(Sheet1).csv"
# OUTPUT_CSV = "linkedin_companies_with_logo_full.csv"
# URL_COLUMN = "URL"
# LINKEDIN_EMAIL = "asimh0596@gmail.com"
# LINKEDIN_PASSWORD = "Hamzaasimm@2004"

# # --- GLOBAL DRIVER MANAGEMENT ---
# selenium_driver = None
# selenium_uses = 0
# MAX_SELENIUM_USES = 200
# SAVE_INTERVAL = 10

# # --- URL CACHE ---
# url_logo_cache = {}

# def get_driver():
#     """Creates or reuses a Selenium driver, restarting it every MAX_SELENIUM_USES calls."""
#     global selenium_driver, selenium_uses
    
#     if selenium_driver is None or selenium_uses >= MAX_SELENIUM_USES:
#         if selenium_driver:
#             try:
#                 selenium_driver.quit()
#                 print("🔄 Closing old Selenium session...")
#             except Exception as e:
#                 print(f"⚠️ Error closing driver: {e}")
        
#         options = Options()
#         options.add_argument("--start-maximized")
#         options.add_argument("--disable-notifications")
#         options.add_argument("--disable-gpu")
#         options.add_argument("--no-sandbox")
#         options.add_argument("--disable-dev-shm-usage")
#         options.add_argument("--window-size=1920,1080")
#         options.add_argument("--disable-blink-features=AutomationControlled")
#         options.add_experimental_option("excludeSwitches", ["enable-automation"])
#         options.add_experimental_option('useAutomationExtension', False)
        
#         selenium_driver = webdriver.Chrome(
#             service=Service(ChromeDriverManager().install()), 
#             options=options
#         )
        
#         selenium_driver.execute_script("Object.defineProperty(navigator, 'webdriver', {get: () => undefined})")
        
#         selenium_uses = 0
#         print("✅ New Selenium session started.")
    
#     selenium_uses += 1
#     return selenium_driver

# def linkedin_login(driver):
#     """Logs into LinkedIn using provided credentials."""
#     try:
#         print("🔐 Attempting LinkedIn login...")
#         driver.get("https://www.linkedin.com/login")
#         time.sleep(3)
        
#         wait = WebDriverWait(driver, 10)
        
#         email_field = wait.until(EC.presence_of_element_located((By.ID, "username")))
#         password_field = driver.find_element(By.ID, "password")
        
#         email_field.send_keys(LINKEDIN_EMAIL)
#         password_field.send_keys(LINKEDIN_PASSWORD)
#         password_field.submit()
        
#         time.sleep(5)
        
#         if "feed" in driver.current_url or "checkpoint" in driver.current_url:
#             print("✅ Logged in successfully!\n")
#             if "checkpoint" in driver.current_url:
#                 print("⚠️ SECURITY CHECKPOINT DETECTED - Manual verification may be required!")
#                 input("Press Enter after completing verification...")
#             return True
#         else:
#             print("⚠️ Login may have failed - check credentials or captcha")
#             return False
            
#     except Exception as e:
#         print(f"❌ Login error: {e}")
#         return False

# def check_logo_exists(url):
#     """Checks if a company page has a logo image. Uses cache for duplicate URLs."""
#     global selenium_driver, url_logo_cache
    
#     # Check cache first
#     if url in url_logo_cache:
#         print(f"   ♻️  Using cached result for this URL")
#         return url_logo_cache[url]
    
#     try:
#         driver = get_driver()
#         driver.get(url)
        
#         time.sleep(4 + (selenium_uses % 3))
        
#         selectors = [
#             "img.org-top-card-primary-content__logo",
#             "div.org-top-card-primary-content__logo-container img",
#             "img[alt*='logo']",
#             ".org-top-card__logo img",
#             "div.org-page-details__top-card-logo img"
#         ]
        
#         result = 0
#         for selector in selectors:
#             try:
#                 logos = driver.find_elements(By.CSS_SELECTOR, selector)
#                 if len(logos) > 0:
#                     for logo in logos:
#                         if logo.get_attribute("src") and "data:image" not in logo.get_attribute("src"):
#                             result = 1
#                             break
#                 if result == 1:
#                     break
#             except:
#                 continue
        
#         url_logo_cache[url] = result
#         return result
        
#     except Exception as e:
#         error_msg = str(e).lower()
        
#         if "invalid session id" in error_msg or "session deleted" in error_msg:
#             print("⚠️ Invalid session detected — restarting ChromeDriver...")
#             try:
#                 if selenium_driver:
#                     selenium_driver.quit()
#             except:
#                 pass
#             selenium_driver = None
#             time.sleep(3)
#             driver = get_driver()
#             linkedin_login(driver)
#             return check_logo_exists(url)
        
#         if "429" in error_msg or "too many requests" in error_msg:
#             print("⚠️ Rate limited! Waiting 60 seconds...")
#             time.sleep(60)
#             return check_logo_exists(url)
        
#         print(f"⚠️ Error checking {url}: {e}")
#         url_logo_cache[url] = 0
#         return 0

# def save_progress(df, output_file):
#     """Saves the DataFrame to CSV."""
#     try:
#         df.to_csv(output_file, index=False)
#         print(f"💾 Progress saved to {output_file}")
#     except Exception as e:
#         print(f"❌ Error saving progress: {e}")

# def main():
#     global selenium_driver, url_logo_cache
    
#     print("="*60)
#     print("🚀 LinkedIn Company Logo Scraper")
#     print("="*60)
#     print(f"⏰ Started at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
    
#     if not os.path.exists(INPUT_CSV):
#         print(f"❌ ERROR: Input file not found: {INPUT_CSV}")
#         return
    
#     try:
#         df = pd.read_csv(INPUT_CSV)
#         print(f"📊 Loaded {len(df)} rows from {INPUT_CSV}")
#     except Exception as e:
#         print(f"❌ Error reading CSV: {e}")
#         return
    
#     if URL_COLUMN not in df.columns:
#         print(f"❌ ERROR: Column '{URL_COLUMN}' not found in CSV")
#         print(f"Available columns: {', '.join(df.columns)}")
#         return
    
#     duplicate_count = df[URL_COLUMN].duplicated().sum()
#     unique_urls = df[URL_COLUMN].nunique()
#     print(f"🔗 Unique URLs: {unique_urls}")
#     print(f"🔄 Duplicate URLs: {duplicate_count}\n")
    
#     if "has_logo" not in df.columns:
#         df["has_logo"] = 0
    
#     if os.path.exists(OUTPUT_CSV):
#         print(f"📂 Found existing output file. Loading cache...")
#         try:
#             existing_df = pd.read_csv(OUTPUT_CSV)
#             if "has_logo" in existing_df.columns and URL_COLUMN in existing_df.columns:
#                 for idx, row in existing_df.iterrows():
#                     url = row[URL_COLUMN]
#                     has_logo_val = row["has_logo"]
#                     if not pd.isna(url) and str(url).strip() != "" and has_logo_val in [0, 1]:
#                         url_logo_cache[url] = int(has_logo_val)
#                         df.loc[df[URL_COLUMN] == url, "has_logo"] = int(has_logo_val)
#                 print(f"♻️  Loaded {len(url_logo_cache)} cached results from previous run\n")
#         except Exception as e:
#             print(f"⚠️ Could not load existing output: {e}\n")
    
#     driver = get_driver()
#     if not linkedin_login(driver):
#         print("❌ Login failed. Exiting...")
#         return
    
#     total = len(df)
#     processed = (df["has_logo"] != 0).sum()
    
#     print(f"🔍 Processing {total} company URLs...")
#     print(f"✅ Already processed: {processed}")
#     print(f"⏳ Remaining: {total - processed}\n")
    
#     urls_checked = 0
    
#     for i in range(len(df)):
#         if df.at[i, "has_logo"] != 0:
#             continue
        
#         url = df.at[i, URL_COLUMN]
        
#         if pd.isna(url) or str(url).strip() == "":
#             print(f"⏭️  ({i+1}/{total}) Skipping empty URL")
#             df.at[i, "has_logo"] = -1
#             continue
        
#         is_cached = url in url_logo_cache
        
#         print(f"🔎 ({i+1}/{total}) Checking: {url}")
        
#         try:
#             df.at[i, "has_logo"] = check_logo_exists(url)
            
#             if not is_cached:
#                 urls_checked += 1
            
#             status = "✅ HAS LOGO" if df.at[i, "has_logo"] == 1 else "❌ NO LOGO"
#             print(f"   {status}\n")
#         except KeyboardInterrupt:
#             print("\n⚠️ Script interrupted by user. Saving progress...")
#             save_progress(df, OUTPUT_CSV)
#             if selenium_driver:
#                 selenium_driver.quit()
#             return
#         except Exception as e:
#             print(f"❌ Unexpected error: {e}\n")
#             df.at[i, "has_logo"] = -1
        
#         if (i + 1) % SAVE_INTERVAL == 0:
#             save_progress(df, OUTPUT_CSV)
        
#         if is_cached:
#             time.sleep(0.5)
#         else:
#             time.sleep(2 + (i % 3))
    
#     print("\n" + "="*60)
#     print("🎉 SCRAPING COMPLETE!")
#     save_progress(df, OUTPUT_CSV)
    
#     has_logo = (df["has_logo"] == 1).sum()
#     no_logo = (df["has_logo"] == 0).sum()
#     errors = (df["has_logo"] == -1).sum()
    
#     print(f"\n📊 Final Statistics:")
#     print(f"   ✅ Has Logo: {has_logo}")
#     print(f"   ❌ No Logo: {no_logo}")
#     print(f"   ⚠️  Errors: {errors}")
#     print(f"   📁 Total Rows: {total}")
#     print(f"   🔗 Unique URLs Checked: {urls_checked}")
#     print(f"   ♻️  Cache Hits: {total - processed - urls_checked}")
#     print(f"\n⏰ Completed at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
#     print("="*60)
    
#     if selenium_driver:
#         try:
#             selenium_driver.quit()
#             print("🔒 Browser closed.")
#         except:
#             pass

# if __name__ == "__main__":
#     try:
#         main()
#     except KeyboardInterrupt:
#         print("\n⚠️ Script terminated by user.")
#     except Exception as e:
#         print(f"\n❌ Fatal error: {e}")
#     finally:
#         if selenium_driver:
#             try:
#                 selenium_driver.quit()
#             except:
#                 pass























import pandas as pd
import time
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager
import os
from datetime import datetime

# --- CONFIGURATION ---
INPUT_CSV = r"C:\Users\hasna\OneDrive\Documents\linkedin_Scrape\urls_without_logo.csv"
OUTPUT_CSV = "linkedin_com.csv"
URL_COLUMN = "URL"
LINKEDIN_EMAIL = "asimh0596@gmail.com"
LINKEDIN_PASSWORD = "Hamzaasimm@2004"

# --- GLOBAL DRIVER MANAGEMENT ---
selenium_driver = None
selenium_uses = 0
MAX_SELENIUM_USES = 200
SAVE_INTERVAL = 10
PAGE_LOAD_TIMEOUT = 20

# --- URL CACHE ---
url_logo_cache = {}

def get_driver():
    """Creates or reuses a Selenium driver, restarting it every MAX_SELENIUM_USES calls."""
    global selenium_driver, selenium_uses
    
    if selenium_driver is None or selenium_uses >= MAX_SELENIUM_USES:
        if selenium_driver:
            try:
                selenium_driver.quit()
                print("🔄 Closing old Selenium session...")
                time.sleep(2)
            except Exception as e:
                print(f"⚠️ Error closing driver: {e}")
        
        options = Options()
        options.add_argument("--start-maximized")
        options.add_argument("--disable-notifications")
        options.add_argument("--disable-gpu")
        options.add_argument("--no-sandbox")
        options.add_argument("--disable-dev-shm-usage")
        options.add_argument("--window-size=1920,1080")
        options.add_argument("--disable-blink-features=AutomationControlled")
        options.add_experimental_option("excludeSwitches", ["enable-automation"])
        options.add_experimental_option('useAutomationExtension', False)
        
        selenium_driver = webdriver.Chrome(
            service=Service(ChromeDriverManager().install()), 
            options=options
        )
        
        selenium_driver.set_page_load_timeout(PAGE_LOAD_TIMEOUT)
        selenium_driver.execute_script("Object.defineProperty(navigator, 'webdriver', {get: () => undefined})")
        
        selenium_uses = 0
        print("✅ New Selenium session started.")
    
    selenium_uses += 1
    return selenium_driver

def linkedin_login(driver):
    """Logs into LinkedIn using provided credentials."""
    try:
        print("🔐 Attempting LinkedIn login...")
        driver.get("https://www.linkedin.com/login")
        time.sleep(3)
        
        wait = WebDriverWait(driver, 10)
        
        email_field = wait.until(EC.presence_of_element_located((By.ID, "username")))
        password_field = driver.find_element(By.ID, "password")
        
        email_field.send_keys(LINKEDIN_EMAIL)
        password_field.send_keys(LINKEDIN_PASSWORD)
        password_field.submit()
        
        time.sleep(5)
        
        if "feed" in driver.current_url or "checkpoint" in driver.current_url:
            print("✅ Logged in successfully!\n")
            if "checkpoint" in driver.current_url:
                print("⚠️ SECURITY CHECKPOINT DETECTED - Manual verification may be required!")
                input("Press Enter after completing verification...")
            return True
        else:
            print("⚠️ Login may have failed - check credentials or captcha")
            return False
            
    except Exception as e:
        print(f"❌ Login error: {e}")
        return False

def check_logo_exists(url):
    """Checks if a company page has a logo image. Uses cache for duplicate URLs."""
    global selenium_driver, url_logo_cache
    
    if url in url_logo_cache:
        print(f"   ♻️  Using cached result")
        return url_logo_cache[url]
    
    retry_count = 0
    max_retries = 2
    
    while retry_count < max_retries:
        try:
            driver = get_driver()
            
            try:
                driver.get(url)
            except Exception as timeout_error:
                if "timeout" in str(timeout_error).lower():
                    print(f"   ⏱️  Page load timeout")
                    url_logo_cache[url] = -1
                    return -1
                raise timeout_error
            
            time.sleep(5)
            
            # Updated selectors for LinkedIn company pages
            selectors = [
                "img.org-top-card-primary-content__logo",
                "img.EntityPhoto-square-3",
                "img[alt*='logo' i]",
                "img[alt*='Logo' i]",
                "div.org-top-card-primary-content__logo-container img",
                ".org-top-card-primary-content__logo",
                "div[class*='logo'] img",
                "img.evi-image",
                "img.org-top-card-summary-info-list__logo"
            ]
            
            result = 0
            
            # Try each selector
            for selector in selectors:
                try:
                    logos = driver.find_elements(By.CSS_SELECTOR, selector)
                    for logo in logos:
                        src = logo.get_attribute("src")
                        if src and len(src) > 20 and "data:image" not in src:
                            result = 1
                            print(f"   ✓ Logo found with selector: {selector}")
                            break
                    if result == 1:
                        break
                except:
                    continue
            
            # Alternative: Check for any img tag in the header area
            if result == 0:
                try:
                    header_images = driver.find_elements(By.CSS_SELECTOR, "div.org-top-card-summary-info-list img, section img")
                    for img in header_images:
                        src = img.get_attribute("src")
                        if src and len(src) > 20 and "data:image" not in src and ("media" in src or "image" in src):
                            result = 1
                            print(f"   ✓ Logo found in header images")
                            break
                except:
                    pass
            
            url_logo_cache[url] = result
            return result
            
        except Exception as e:
            error_msg = str(e).lower()
            
            if "timeout" in error_msg or "timed out" in error_msg:
                print(f"   ⏱️  Timeout error")
                url_logo_cache[url] = -1
                return -1
            
            if "invalid session id" in error_msg or "session deleted" in error_msg:
                print("   ⚠️ Invalid session - restarting driver...")
                try:
                    if selenium_driver:
                        selenium_driver.quit()
                except:
                    pass
                selenium_driver = None
                time.sleep(3)
                
                if retry_count < max_retries - 1:
                    retry_count += 1
                    print(f"   🔄 Retry {retry_count}/{max_retries}")
                    continue
                else:
                    driver = get_driver()
                    linkedin_login(driver)
                    url_logo_cache[url] = -1
                    return -1
            
            if "429" in error_msg or "too many requests" in error_msg:
                print("   ⚠️ Rate limited! Waiting 60 seconds...")
                time.sleep(60)
                if retry_count < max_retries - 1:
                    retry_count += 1
                    continue
            
            print(f"   ⚠️ Error: {str(e)[:100]}")
            url_logo_cache[url] = -1
            return -1
    
    url_logo_cache[url] = -1
    return -1

def save_progress(df, output_file):
    """Saves the DataFrame to CSV."""
    try:
        df.to_csv(output_file, index=False)
        print(f"💾 Progress saved to {output_file}")
    except Exception as e:
        print(f"❌ Error saving progress: {e}")

def main():
    global selenium_driver, url_logo_cache
    
    print("="*60)
    print("🚀 LinkedIn Company Logo Scraper (FIXED)")
    print("="*60)
    print(f"⏰ Started at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
    
    if not os.path.exists(INPUT_CSV):
        print(f"❌ ERROR: Input file not found: {INPUT_CSV}")
        return
    
    try:
        df = pd.read_csv(INPUT_CSV)
        print(f"📊 Loaded {len(df)} rows from {INPUT_CSV}")
    except Exception as e:
        print(f"❌ Error reading CSV: {e}")
        return
    
    if URL_COLUMN not in df.columns:
        print(f"❌ ERROR: Column '{URL_COLUMN}' not found in CSV")
        print(f"Available columns: {', '.join(df.columns)}")
        return
    
    duplicate_count = df[URL_COLUMN].duplicated().sum()
    unique_urls = df[URL_COLUMN].nunique()
    print(f"🔗 Unique URLs: {unique_urls}")
    print(f"🔄 Duplicate URLs: {duplicate_count}\n")
    
    if "has_logo" not in df.columns:
        df["has_logo"] = 0
    
    if os.path.exists(OUTPUT_CSV):
        print(f"📂 Found existing output file. Loading cache...")
        try:
            existing_df = pd.read_csv(OUTPUT_CSV)
            if "has_logo" in existing_df.columns and URL_COLUMN in existing_df.columns:
                cache_count = 0
                for idx, row in existing_df.iterrows():
                    url = row[URL_COLUMN]
                    has_logo_val = row["has_logo"]
                    if not pd.isna(url) and str(url).strip() != "" and has_logo_val in [1]:  # Only cache positive results
                        url_logo_cache[url] = int(has_logo_val)
                        df.loc[df[URL_COLUMN] == url, "has_logo"] = int(has_logo_val)
                        cache_count += 1
                print(f"♻️  Loaded {cache_count} cached POSITIVE results (rechecking negatives)\n")
        except Exception as e:
            print(f"⚠️ Could not load existing output: {e}\n")
    
    driver = get_driver()
    if not linkedin_login(driver):
        print("❌ Login failed. Exiting...")
        return
    
    total = len(df)
    processed = (df["has_logo"] == 1).sum()  # Only count confirmed logos
    
    print(f"🔍 Processing {total} company URLs...")
    print(f"✅ Already confirmed with logo: {processed}")
    print(f"⏳ Remaining to check: {total - processed}\n")
    
    urls_checked = 0
    
    for i in range(len(df)):
        if df.at[i, "has_logo"] == 1:  # Skip only confirmed logos
            continue
        
        url = df.at[i, URL_COLUMN]
        
        if pd.isna(url) or str(url).strip() == "":
            print(f"⏭️  ({i+1}/{total}) Skipping empty URL")
            df.at[i, "has_logo"] = -1
            continue
        
        is_cached = url in url_logo_cache and url_logo_cache[url] == 1
        
        print(f"🔎 ({i+1}/{total}) Checking: {url}")
        
        try:
            result = check_logo_exists(url)
            df.at[i, "has_logo"] = result
            
            if not is_cached:
                urls_checked += 1
            
            if result == 1:
                status = "✅ HAS LOGO"
            elif result == -1:
                status = "⚠️  FAILED/TIMEOUT"
            else:
                status = "❌ NO LOGO"
            print(f"   {status}\n")
            
        except KeyboardInterrupt:
            print("\n⚠️ Script interrupted by user. Saving progress...")
            save_progress(df, OUTPUT_CSV)
            if selenium_driver:
                try:
                    selenium_driver.quit()
                except:
                    pass
            return
        except Exception as e:
            print(f"❌ Unexpected error: {e}\n")
            df.at[i, "has_logo"] = -1
        
        if (i + 1) % SAVE_INTERVAL == 0:
            save_progress(df, OUTPUT_CSV)
        
        if is_cached:
            time.sleep(0.5)
        else:
            time.sleep(3 + (i % 2))
    
    print("\n" + "="*60)
    print("🎉 SCRAPING COMPLETE!")
    save_progress(df, OUTPUT_CSV)
    
    has_logo = (df["has_logo"] == 1).sum()
    no_logo = (df["has_logo"] == 0).sum()
    errors = (df["has_logo"] == -1).sum()
    
    print(f"\n📊 Final Statistics:")
    print(f"   ✅ Has Logo: {has_logo}")
    print(f"   ❌ No Logo: {no_logo}")
    print(f"   ⚠️  Errors/Timeouts: {errors}")
    print(f"   📁 Total Rows: {total}")
    print(f"   🔗 URLs Checked This Run: {urls_checked}")
    print(f"\n⏰ Completed at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("="*60)
    
    if selenium_driver:
        try:
            selenium_driver.quit()
            print("🔒 Browser closed.")
        except:
            pass

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n⚠️ Script terminated by user.")
    except Exception as e:
        print(f"\n❌ Fatal error: {e}")
    finally:
        if selenium_driver:
            try:
                selenium_driver.quit()
            except:
                pass