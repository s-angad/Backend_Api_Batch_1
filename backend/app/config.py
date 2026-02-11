"""Configuration module for environment variables and defaults."""

import os


REQUEST_TIMEOUT = int(os.environ.get('REQUEST_TIMEOUT', 10))

# Optional: GitHub token for higher rate limits (5000/hour vs 60/hour)
GITHUB_TOKEN = os.environ.get('GITHUB_TOKEN', '')

# Mandatory rate limits (tokens per second)
RATE_LIMITS = {
    'leetcode': 1.0/0.9,  # 1 token per 900ms
    'codeforces': 1.0/0.6,  # 2 tokens per 600ms  
    'github': 1.0,  # 1 token per 1000ms
    'linkedin': 0.2  # 1 token per 5s
}

SELENIUM_ENABLED = os.environ.get('SELENIUM_ENABLED', 'false').lower() == 'true'

MAX_FILE_SIZE_MB = int(os.environ.get('MAX_FILE_SIZE_MB', 10))

# Platform-specific delays (no burst allowed)
PLATFORM_DELAYS = {
    'leetcode': 0.9,  # 900ms
    'codeforces': 0.6,  # 600ms
    'github': 1.0,  # 1000ms
    'linkedin': 5.0  # 5s
}

MAX_RETRIES = 2
BACKOFF_BASE = 1
