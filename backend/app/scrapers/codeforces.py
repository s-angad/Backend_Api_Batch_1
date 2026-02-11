"""Codeforces profile scraper using official API."""

import requests
from app.config import REQUEST_TIMEOUT


def scrape_codeforces_profile(username):
    """Scrape Codeforces profile data using official API."""
    if not username:
        raise ValueError("USERNAME_MISSING")
    
    username = username.strip()
    api_url = f"https://codeforces.com/api/user.info?handles={username}"
    
    headers = {
        'User-Agent': 'Mozilla/5.0',
        'Accept': 'application/json'
    }
    
    try:
        response = requests.get(api_url, headers=headers, timeout=REQUEST_TIMEOUT)
        
        if response.status_code == 403:
            raise ValueError("PROFILE_NOT_FOUND")
        
        response.raise_for_status()
        data = response.json()
        
        if data.get('status') != 'OK':
            raise ValueError("PROFILE_NOT_FOUND")
        
        result = data.get('result', [])
        if not result:
            raise ValueError("PROFILE_NOT_FOUND")
        
        rating = result[0].get('rating')
        if rating and isinstance(rating, int):
            return rating
        
        raise ValueError("RATING_NOT_FOUND")
    
    except requests.exceptions.Timeout:
        raise TimeoutError("REQUEST_TIMEOUT")
    except requests.exceptions.RequestException as e:
        raise ValueError(f"REQUEST_ERROR: {str(e)}")
