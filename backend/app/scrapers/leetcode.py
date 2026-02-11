"""LeetCode profile scraper using official GraphQL API."""

import requests
from app.config import REQUEST_TIMEOUT


def scrape_leetcode_profile(username):
    """Scrape LeetCode profile data using official GraphQL API."""
    if not username:
        raise ValueError("USERNAME_MISSING")
    
    username = username.strip().rstrip('/')
    if username.startswith('u/'):
        username = username[2:]
    
    graphql_url = "https://leetcode.com/graphql"
    headers = {
        "Content-Type": "application/json",
        "User-Agent": "Mozilla/5.0",
        "Referer": "https://leetcode.com/"
    }
    
    query = {
        "query": """query getUserProfile($username: String!) {
            matchedUser(username: $username) {
                profile {
                    ranking
                }
            }
        }""",
        "variables": {"username": username}
    }
    
    try:
        response = requests.post(graphql_url, json=query, headers=headers, timeout=REQUEST_TIMEOUT)
        
        if response.status_code == 403:
            raise ValueError("PROFILE_NOT_FOUND")
        
        response.raise_for_status()
        data = response.json()
        
        matched_user = data.get('data', {}).get('matchedUser')
        if matched_user is None:
            raise ValueError("PROFILE_NOT_FOUND")
        
        ranking = matched_user.get('profile', {}).get('ranking')
        if ranking and isinstance(ranking, int):
            return ranking
        
        raise ValueError("RANKING_NOT_FOUND")
    
    except requests.exceptions.Timeout:
        raise TimeoutError("REQUEST_TIMEOUT")
    except requests.exceptions.RequestException as e:
        raise ValueError(f"REQUEST_ERROR: {str(e)}")
