"""Rate limiting and scheduling utilities."""

import time
from app.config import RATE_LIMITS, PLATFORM_DELAYS, MAX_RETRIES, BACKOFF_BASE


class TokenBucket:
    """Token bucket rate limiter implementation."""
    
    def __init__(self, rate):
        self.rate = rate  # tokens per second
        self.tokens = 1.0  # start with 1 token
        self.last_update = time.time()
    
    def acquire(self):
        """Acquire a token, blocking if necessary."""
        now = time.time()
        elapsed = now - self.last_update
        
        # Add tokens based on elapsed time
        self.tokens = min(1.0, self.tokens + elapsed * self.rate)
        self.last_update = now
        
        if self.tokens >= 1.0:
            self.tokens -= 1.0
            return True
        
        # Need to wait for token
        sleep_time = (1.0 - self.tokens) / self.rate
        time.sleep(sleep_time)
        self.tokens = 0.0
        self.last_update = time.time()
        return True


class RoundRobinScheduler:
    """Round-robin scheduler for distributing scraping tasks."""
    
    def __init__(self):
        self.limiters = {
            platform: TokenBucket(rate)
            for platform, rate in RATE_LIMITS.items()
        }
    
    def execute_with_retry(self, platform, func, *args, **kwargs):
        """Execute function with rate limiting and retry logic."""
        for attempt in range(MAX_RETRIES + 1):
            try:
                # Acquire token (blocks if necessary)
                self.limiters[platform].acquire()
                
                # Apply platform-specific delay
                time.sleep(PLATFORM_DELAYS[platform])
                
                result = func(*args, **kwargs)
                return result, None
            
            except TimeoutError as e:
                if attempt < MAX_RETRIES:
                    backoff = BACKOFF_BASE * (2 ** attempt)
                    time.sleep(backoff)
                    continue
                return None, str(e)
            
            except PermissionError as e:
                # Don't retry on permission errors (blocked/captcha)
                return None, str(e)
            
            except ValueError as e:
                # Don't retry on validation errors (missing data, parse errors)
                return None, str(e)
            
            except Exception as e:
                if attempt < MAX_RETRIES:
                    backoff = BACKOFF_BASE * (2 ** attempt)
                    time.sleep(backoff)
                    continue
                return None, str(e)
        
        return None, "Max retries exceeded"
