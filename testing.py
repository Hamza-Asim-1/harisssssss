# import pickle
# import time
# from selenium import webdriver
# from selenium.webdriver.chrome.service import Service
# from selenium.webdriver.common.by import By
# from selenium.webdriver.chrome.options import Options
# from webdriver_manager.chrome import ChromeDriverManager

# LINKEDIN_EMAIL = "asimh0596@gmail.com"
# LINKEDIN_PASSWORD = "Hamzaasimm@2004"

# options = Options()
# options.add_argument("--start-maximized")
# driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)

# driver.get("https://www.linkedin.com/login")
# time.sleep(3)
# driver.find_element(By.ID, "username").send_keys(LINKEDIN_EMAIL)
# driver.find_element(By.ID, "password").send_keys(LINKEDIN_PASSWORD)
# driver.find_element(By.ID, "password").submit()
# time.sleep(5)

# pickle.dump(driver.get_cookies(), open("linkedin_cookies.pkl", "wb"))
# print("✅ Cookies saved to linkedin_cookies.pkl")
# driver.quit()


















import os
import pandas as pd

# --- CONFIGURATION --
INPUT_CSV = r"C:\Users\hasna\OneDrive\Documents\linkedin_Scrape\linkedin_companies_with_logo_full.csv"   # change this to your file path
OUTPUT_CSV_ZERO = r"C:\path\to\urls_without_logo.csv"  # new CSV for has_logo == 0

# --- READ INPUT FILE ---
df = pd.read_csv(INPUT_CSV)

# --- FILTER ROWS WHERE has_logo == 0 ---
df_no_logo = df[df['has_logo'] == 0]

# --- SAVE TO NEW CSV ---
# ensure parent directory exists (if path includes directories)
parent = os.path.dirname(OUTPUT_CSV_ZERO)
if parent:
	os.makedirs(parent, exist_ok=True)

df_no_logo.to_csv(OUTPUT_CSV_ZERO, index=False)

print(f"✅ Done! Saved {len(df_no_logo)} URLs without logos to '{OUTPUT_CSV_ZERO}'")
