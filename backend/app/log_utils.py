"""Structured logging utilities."""

from enum import Enum
from datetime import datetime


class LogStatus(Enum):
    """Log status enumeration."""
    SUCCESS = "SUCCESS"
    ERROR = "ERROR"
    BLOCKED = "BLOCKED"
    TIMEOUT = "TIMEOUT"
    NOT_FOUND = "NOT_FOUND"


class LogCollector:
    """Collects logs in memory."""
    
    def __init__(self):
        self.logs = []
    
    def log_event(self, row_id, platform, url, status, message):
        """Log an event with structured data."""
        log_entry = {
            'timestamp': datetime.utcnow().isoformat() + 'Z',
            'row_id': row_id,
            'platform': platform,
            'url': url or '',
            'status': status.value if isinstance(status, LogStatus) else status,
            'message': message
        }
        self.logs.append(log_entry)
    
    def get_logs(self):
        """Return all collected logs."""
        return self.logs
