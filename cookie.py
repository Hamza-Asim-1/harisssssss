# # # import requests
# # # import pickle
# # # import pandas as pd
# # # from bs4 import BeautifulSoup
# # # from concurrent.futures import ThreadPoolExecutor

# # # INPUT_CSV = r"C:\Users\hasna\OneDrive\Documents\linkedin_Scrape\companies(Sheet1).csv"
# # # OUTPUT_CSV = "linkedin_companies_with_logo_cookie.csv"
# # # URL_COLUMN = "URL"

# # # cookies = pickle.load(open("linkedin_cookies.pkl", "rb"))
# # # session = requests.Session()
# # # for cookie in cookies:
# # #     session.cookies.set(cookie['name'], cookie['value'])

# # # HEADERS = {
# # #     "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
# # #                   "AppleWebKit/537.36 (KHTML, like Gecko) "
# # #                   "Chrome/141.0.0.0 Safari/537.36",
# # #     "Referer": "https://www.linkedin.com/",
# # # }

# # # def check_logo_exists(url):
# # #     try:
# # #         res = session.get(url, headers=HEADERS, timeout=15)
# # #         if res.status_code != 200:
# # #             return 0
# # #         soup = BeautifulSoup(res.text, "html.parser")
# # #         img = soup.find("img", {"class": "org-top-card-primary-content__logo"})
# # #         if img and "media.licdn.com" in img.get("src", ""):
# # #             return 1
# # #         return 0
# # #     except Exception:
# # #         return 0

# # # def main():
# # #     df = pd.read_csv(INPUT_CSV)
# # #     df["has_logo"] = 0
# # #     urls = df[URL_COLUMN].tolist()

# # #     with ThreadPoolExecutor(max_workers=8) as executor:
# # #         results = list(executor.map(check_logo_exists, urls))

# # #     df["has_logo"] = results
# # #     df.to_csv(OUTPUT_CSV, index=False)
# # #     print(f"✅ Done! Results saved to {OUTPUT_CSV}")

# # # if __name__ == "__main__":
# # #     main()



















# # import requests, pickle
# # from bs4 import BeautifulSoup

# # cookies = pickle.load(open("linkedin_cookies.pkl", "rb"))
# # session = requests.Session()
# # for c in cookies:
# #     session.cookies.set(c['name'], c['value'])

# # url = "https://www.linkedin.com/company/huntress-talent/"
# # res = session.get(url, headers={"User-Agent": "Mozilla/5.0"}, timeout=15)
# # print(res.status_code)

# # print(res.text[:1500])  # print first part of the HTML













# import requests

# url = "https://media.licdn.com/dms/image/v2/C4D0BAQFmCGFYxu-5ww/company-logo_100_100/company-logo_100_100/0/1630702319298/huntress_talent_logo?e=1763596800&v=beta&t=enwtYHODTMn9FiApZINC1zUoOt4bgbLWiJ7AQBbC9_U"

# headers = {
#     "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/141.0.0.0 Safari/537.36",
#     "Referer": "https://www.linkedin.com/",
#     "Accept": "image/webp,image/apng,image/*,*/*;q=0.8",
# }

# response = requests.get(url, headers=headers)

# print(response.status_code)
# print(response.headers.get("Content-Type"))








































# hybrid_linkedin_logo_checker.py
import time
import pickle
import math
import random
import pandas as pd
import requests
from bs4 import BeautifulSoup
from concurrent.futures import ThreadPoolExecutor, as_completed
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager

# CONFIG
INPUT_CSV = r"C:\Users\hasna\OneDrive\Documents\linkedin_Scrape\companies(Sheet1).csv"
OUTPUT_CSV = "linkedin_companies_with_logo_hybrid.csv"
COOKIES_PKL = "linkedin_cookies.pkl"
URL_COLUMN = "URL"

LINKEDIN_EMAIL = "asimh0596@gmail.com"
LINKEDIN_PASSWORD = "Hamzaasimm@2004"

# Tunables
MAX_THREADS = 8                 # for requests-based checks (keep modest)
REQUEST_TIMEOUT = 15
SAVE_EVERY = 50                 # save partial CSV every N processed
RETRY_ATTEMPTS = 3
BASE_SLEEP = 0.5                # base sleep between requests (polite)

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                  "AppleWebKit/537.36 (KHTML, like Gecko) "
                  "Chrome/141.0.0.0 Safari/537.36",
    "Referer": "https://www.linkedin.com/",
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,*/*;q=0.8",
}


# ---------- helper: Selenium login & save cookies ----------
def selenium_login_and_save_cookies():
    options = Options()
    options.add_argument("--start-maximized")
    # comment out headless if you want to see the browser for debugging:
    options.add_argument("--headless=new")
    options.add_argument("--disable-gpu")
    options.add_argument("--no-sandbox")
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)

    try:
        driver.get("https://www.linkedin.com/login")
        time.sleep(2)
        driver.find_element(By.ID, "username").send_keys(LINKEDIN_EMAIL)
        driver.find_element(By.ID, "password").send_keys(LINKEDIN_PASSWORD)
        driver.find_element(By.ID, "password").submit()
        time.sleep(5)  # allow login / redirect

        cookies = driver.get_cookies()
        pickle.dump(cookies, open(COOKIES_PKL, "wb"))
        print(f"✅ Selenium login successful — saved {len(cookies)} cookies to {COOKIES_PKL}")
    finally:
        driver.quit()


# ---------- helper: build requests.Session with cookies ----------
def build_session_from_cookies():
    session = requests.Session()
    session.headers.update(HEADERS)
    try:
        cookies = pickle.load(open(COOKIES_PKL, "rb"))
    except FileNotFoundError:
        raise RuntimeError(f"Cookie file {COOKIES_PKL} not found — run selenium_login_and_save_cookies() first")

    for c in cookies:
        # set cookie in the session (requests handles domain automatically)
        session.cookies.set(c['name'], c['value'], domain=c.get('domain'))
    return session


# ---------- helper: check an image URL quickly ----------
def is_image_url_available(session, img_url):
    try:
        # HEAD first — sometimes HEAD is blocked; fallback to GET if HEAD returns html
        r = session.head(img_url, allow_redirects=True, timeout=REQUEST_TIMEOUT)
        content_type = r.headers.get("Content-Type", "")
        if r.status_code == 200 and content_type.startswith("image/"):
            return True
        # fallback GET (smaller chance of being blocked)
        r = session.get(img_url, stream=True, timeout=REQUEST_TIMEOUT)
        content_type = r.headers.get("Content-Type", "")
        if r.status_code == 200 and content_type.startswith("image/"):
            return True
    except Exception:
        return False
    return False


# ---------- fallback Selenium extractor for a single URL ----------
def selenium_extract_logo_src(url):
    options = Options()
    options.add_argument("--headless=new")
    options.add_argument("--disable-gpu")
    options.add_argument("--no-sandbox")
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)
    try:
        driver.get(url)
        time.sleep(4)  # let React load
        # Try a few selectors used on LinkedIn org pages
        selectors = [
            "img.org-top-card-primary-content__logo",
            "div.org-top-card-primary-content__logo-container img",
            "img.org-people-profile-card__profile-image",
            "img[src*='media.licdn.com/dms/image']"
        ]
        for sel in selectors:
            elems = driver.find_elements(By.CSS_SELECTOR, sel)
            if elems:
                src = elems[0].get_attribute("src")
                if src:
                    return src
        # try to search for any img with media.licdn.com
        imgs = driver.find_elements(By.TAG_NAME, "img")
        for i in imgs:
            s = i.get_attribute("src") or ""
            if "media.licdn.com" in s:
                return s
        return None
    finally:
        driver.quit()


# ---------- main per-URL logic (requests-first, then selenium fallback) ----------
def process_single(url, session):
    url = url.strip()
    if not url:
        return 0

    # Respect simple polite delay
    time.sleep(BASE_SLEEP + random.random() * 0.5)

    # 1) Try a few attempts with requests-only: fetch company page
    for attempt in range(RETRY_ATTEMPTS):
        try:
            r = session.get(url, timeout=REQUEST_TIMEOUT)
            # If we got a non-HTML response (rare), treat as fail
            if r.status_code != 200 or "html" not in r.headers.get("Content-Type", ""):
                # small backoff and retry
                time.sleep(1 + attempt * 1.5)
                continue

            html = r.text
            # fast heuristic: look for media.licdn.com occurrence
            if "media.licdn.com" in html:
                soup = BeautifulSoup(html, "html.parser")
                # look for any img with media.licdn.com in src
                imgs = soup.find_all("img")
                for img in imgs:
                    src = img.get("src") or ""
                    if "media.licdn.com" in src:
                        # verify the image URL
                        if is_image_url_available(session, src):
                            return 1
                # also search for data blobs / JSON that might include the URL
                # simple string search: find first occurrence and extract surrounding URL
                idx = html.find("media.licdn.com")
                if idx != -1:
                    # try to extract a URL substring around the index
                    start = html.rfind('"', 0, idx)
                    end = html.find('"', idx)
                    if start != -1 and end != -1:
                        candidate = html[start+1:end]
                        if "media.licdn.com" in candidate and is_image_url_available(session, candidate):
                            return 1

            # nothing found in this attempt; small backoff + retry
            time.sleep(0.8 + attempt * 0.6)
        except Exception:
            time.sleep(1 + attempt * 0.7)

    # 2) Requests did not find the logo — use Selenium fallback (slower but reliable)
    try:
        src = selenium_extract_logo_src(url)
        if src and is_image_url_available(session, src):
            return 1
        return 0
    except Exception:
        return 0


# ---------- orchestrator ----------
def main():
    # Step A: Ensure cookies exist (create if missing)
    try:
        _ = pickle.load(open(COOKIES_PKL, "rb"))
    except Exception:
        print("Cookies not found — launching Selenium to login and save cookies.")
        selenium_login_and_save_cookies()

    session = build_session_from_cookies()

    df = pd.read_csv(INPUT_CSV)
    if "has_logo" not in df.columns:
        df["has_logo"] = 0

    urls = df[URL_COLUMN].tolist()
    total = len(urls)
    print(f"Checking {total} URLs (requests-first with Selenium fallback).")

    processed = 0
    # run requests-heavy part in threads (Selenium fallback is inside process_single only when needed)
    with ThreadPoolExecutor(max_workers=MAX_THREADS) as ex:
        futures = {ex.submit(process_single, url, session): idx for idx, url in enumerate(urls)}
        for future in as_completed(futures):
            idx = futures[future]
            try:
                res = future.result()
            except Exception:
                res = 0
            df.at[idx, "has_logo"] = res
            processed += 1

            if processed % SAVE_EVERY == 0 or processed == total:
                df.to_csv(OUTPUT_CSV, index=False)
                print(f"Saved progress: {processed}/{total}")

    df.to_csv(OUTPUT_CSV, index=False)
    print(f"Done. Full results saved to: {OUTPUT_CSV}")


if __name__ == "__main__":
    main()
