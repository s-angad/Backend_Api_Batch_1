"""GitHub profile scraper using official GitHub API."""

import requests
from datetime import datetime, timedelta
from app.config import REQUEST_TIMEOUT, GITHUB_TOKEN


def scrape_github_profile(username):
    """Scrape GitHub profile data using official API."""
    if not username:
        raise ValueError("USERNAME_MISSING")
    
    username = username.strip().rstrip('/')
    
    headers = {
        'Accept': 'application/vnd.github.v3+json',
        'User-Agent': 'Mozilla/5.0'
    }
    
    if GITHUB_TOKEN:
        headers['Authorization'] = f'token {GITHUB_TOKEN}'
    
    try:
        # Get user info for public repos
        user_url = f"https://api.github.com/users/{username}"
        response = requests.get(user_url, headers=headers, timeout=REQUEST_TIMEOUT)
        
        if response.status_code == 404:
            raise ValueError("PROFILE_NOT_FOUND")
        if response.status_code == 403:
            raise ValueError("PROFILE_NOT_FOUND")
        
        response.raise_for_status()
        user_data = response.json()
        public_repos = user_data.get('public_repos')
        
        # Get commits from events API
        commits_12mo = 0
        events_url = f"https://api.github.com/users/{username}/events/public"
        events_response = requests.get(events_url, headers=headers, timeout=REQUEST_TIMEOUT)
        
        if events_response.status_code == 200:
            events = events_response.json()
            cutoff = datetime.now() - timedelta(days=365)
            
            for event in events:
                if event.get('type') == 'PushEvent':
                    try:
                        created_at = datetime.strptime(event['created_at'], '%Y-%m-%dT%H:%M:%SZ')
                        if created_at >= cutoff:
                            commits_12mo += len(event.get('payload', {}).get('commits', []))
                    except:
                        pass
        
        # Try search API for more accurate commit count
        if commits_12mo == 0:
            try:
                one_year_ago = (datetime.now() - timedelta(days=365)).strftime('%Y-%m-%d')
                search_url = f"https://api.github.com/search/commits?q=author:{username}+committer-date:>{one_year_ago}"
                search_headers = headers.copy()
                search_headers['Accept'] = 'application/vnd.github.cloak-preview+json'
                
                search_response = requests.get(search_url, headers=search_headers, timeout=REQUEST_TIMEOUT)
                if search_response.status_code == 200:
                    search_data = search_response.json()
                    commits_12mo = search_data.get('total_count', 0)
            except:
                pass
        
        if public_repos is None:
            raise ValueError("DATA_NOT_FOUND")
        
        return public_repos, commits_12mo
    
    except requests.exceptions.Timeout:
        raise TimeoutError("REQUEST_TIMEOUT")
    except requests.exceptions.RequestException as e:
        raise ValueError(f"REQUEST_ERROR: {str(e)}")
