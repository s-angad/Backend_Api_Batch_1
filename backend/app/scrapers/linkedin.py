"""LinkedIn profile scraper."""

import requests
from bs4 import BeautifulSoup
from app.config import REQUEST_TIMEOUT
from PIL import Image
import io
import os
import time


def scrape_linkedin_profile(url, row_id):
    """Scrape LinkedIn profile data for given URL."""
    if not url:
        raise ValueError("URL_MISSING")
    
    # PHASE 1 - Try without Selenium
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
        "Accept-Language": "en-US,en;q=0.9"
    }
    
    try:
        response = requests.get(url, headers=headers, timeout=REQUEST_TIMEOUT)
        
        if response.status_code == 999:
            raise PermissionError("BLOCKED")
        elif response.status_code == 429:
            raise PermissionError("BLOCKED")
        elif response.status_code == 403:
            raise PermissionError("BLOCKED")
        elif response.status_code == 404:
            raise ValueError("PROFILE_NOT_FOUND")
        
        response.raise_for_status()
        soup = BeautifulSoup(response.text, 'html.parser')
        
        # Check for CAPTCHA
        if 'challenge' in response.text.lower() or 'captcha' in response.text.lower():
            raise PermissionError("CAPTCHA")
        
        # Extract og:image meta tag
        og_image = soup.find('meta', property='og:image')
        if og_image and og_image.get('content'):
            img_url = og_image['content']
            if _is_valid_profile_image(img_url):
                return _download_and_save_photo(img_url, row_id)
        
        # PHASE 2 - Selenium Fallback
        return _selenium_fallback(url, row_id)
    
    except PermissionError:
        raise
    except requests.exceptions.Timeout:
        raise TimeoutError("REQUEST_TIMEOUT")
    except requests.exceptions.RequestException as e:
        if '403' in str(e) or '429' in str(e):
            raise PermissionError("BLOCKED")
        raise ValueError(f"REQUEST_ERROR: {str(e)}")


def _is_valid_profile_image(img_url):
    """Validate if image URL is a valid profile photo."""
    if not img_url:
        return False
    
    img_url_lower = img_url.lower()
    
    # Must be jpg or png
    if not (img_url_lower.endswith('.jpg') or img_url_lower.endswith('.jpeg') or img_url_lower.endswith('.png')):
        return False
    
    # Must not contain anonymous
    if 'anonymous' in img_url_lower:
        return False
    
    return True


def _selenium_fallback(url, row_id):
    """PHASE 2 - Selenium fallback for LinkedIn scraping."""
    try:
        from selenium import webdriver
        from selenium.webdriver.common.by import By
        from selenium.webdriver.support.ui import WebDriverWait
        from selenium.webdriver.support import expected_conditions as EC
        from selenium.webdriver.chrome.options import Options
        
        chrome_options = Options()
        chrome_options.add_argument('--headless')
        chrome_options.add_argument('--no-sandbox')
        chrome_options.add_argument('--disable-dev-shm-usage')
        chrome_options.add_argument('--disable-images')
        chrome_options.add_experimental_option('prefs', {
            'profile.managed_default_content_settings.images': 2
        })
        
        driver = webdriver.Chrome(options=chrome_options)
        driver.set_page_load_timeout(7)
        
        try:
            driver.get(url)
            
            # Wait for profile image
            try:
                img_element = WebDriverWait(driver, 7).until(
                    EC.presence_of_element_located((By.CSS_SELECTOR, 'img.pv-top-card-profile-picture__image'))
                )
            except:
                # Fallback selector
                try:
                    img_element = WebDriverWait(driver, 3).until(
                        EC.presence_of_element_located((By.CSS_SELECTOR, 'img[alt*="profile"]'))
                    )
                except:
                    raise ValueError("NO_PUBLIC_PHOTO")
            
            img_url = img_element.get_attribute('src')
            if img_url and _is_valid_profile_image(img_url):
                return _download_and_save_photo(img_url, row_id)
            else:
                raise ValueError("NO_PUBLIC_PHOTO")
        
        finally:
            driver.quit()
    
    except ImportError:
        raise ValueError("SELENIUM_NOT_AVAILABLE")
    except Exception as e:
        if 'CAPTCHA' in str(e).upper():
            raise PermissionError("CAPTCHA")
        raise ValueError("NO_PUBLIC_PHOTO")


def _download_and_save_photo(img_url, row_id):
    """Download and save profile photo."""
    try:
        response = requests.get(img_url, timeout=REQUEST_TIMEOUT)
        response.raise_for_status()
        
        img = Image.open(io.BytesIO(response.content))
        img = img.convert('RGB')
        
        # Resize to square 300x300
        img = img.resize((300, 300), Image.Resampling.LANCZOS)
        
        photos_dir = 'photos'
        os.makedirs(photos_dir, exist_ok=True)
        
        filename = f"{row_id}.jpg"
        filepath = os.path.join(photos_dir, filename)
        
        img.save(filepath, 'JPEG', quality=85)
        
        return f"photos/{filename}"
    
    except Exception as e:
        raise ValueError(f"PHOTO_SAVE_ERROR: {str(e)}")
