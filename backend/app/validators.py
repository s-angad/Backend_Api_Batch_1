"""Validation utilities for file and URL validation."""

import pandas as pd
from app.config import MAX_FILE_SIZE_MB


REQUIRED_COLUMNS = ['rollno', 'leetcodeurl', 'codeforcesurl', 'linkedinurl', 'githuburl']


def validate_excel_file(file):
    """Validate uploaded Excel file format and size."""
    if not file:
        raise ValueError("No file provided")
    
    if not file.filename:
        raise ValueError("File has no filename")
    
    if not file.filename.endswith('.xlsx'):
        raise ValueError("File must be an Excel file (.xlsx)")
    
    file.seek(0, 2)
    file_size = file.tell()
    file.seek(0)
    
    max_size_bytes = MAX_FILE_SIZE_MB * 1024 * 1024
    if file_size > max_size_bytes:
        raise ValueError(f"File size exceeds {MAX_FILE_SIZE_MB}MB limit")
    
    return True


def validate_headers(headers):
    """Validate Excel headers match expected format."""
    normalized = {h.strip().lower().replace(' ', ''): h for h in headers if pd.notna(h)}
    
    missing = [col for col in REQUIRED_COLUMNS if col not in normalized]
    if missing:
        raise ValueError(f"Missing required columns: {', '.join(missing)}")
    
    return normalized


def sanitize_url(url):
    """Sanitize and validate URL format."""
    if pd.isna(url) or not url or str(url).strip() == '':
        return None
    
    url = str(url).strip()
    
    if not url.startswith(('http://', 'https://')):
        return None
    
    return url
