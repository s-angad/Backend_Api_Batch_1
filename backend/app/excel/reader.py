"""Excel file reader utilities."""

import pandas as pd
from app.validators import sanitize_url


def read_excel_headers(file):
    """Read and return Excel file headers."""
    df = pd.read_excel(file, nrows=0)
    return df.columns.tolist()


def read_excel_rows(file, header_map):
    """Read Excel file and return normalized rows with metadata."""
    df = pd.read_excel(file)
    
    normalized_rows = []
    for idx, row in df.iterrows():
        row_dict = row.to_dict()
        row_id = generate_row_identifier(row_dict, idx + 1, header_map)
        
        normalized_row = {
            "row_index": idx,
            "row_id": row_id,
            "leetcode_url": sanitize_url(row_dict.get(header_map.get('leetcodeurl'))),
            "codeforces_url": sanitize_url(row_dict.get(header_map.get('codeforcesurl'))),
            "linkedin_url": sanitize_url(row_dict.get(header_map.get('linkedinurl'))),
            "github_url": sanitize_url(row_dict.get(header_map.get('githuburl')))
        }
        normalized_rows.append(normalized_row)
    
    return normalized_rows


def read_original_dataframe(file):
    """Read Excel file and return original DataFrame."""
    return pd.read_excel(file)


def extract_identifier_from_url(url, platform):
    """Extract username or identifier from URL."""
    if not url:
        return None
    
    url = str(url).strip().rstrip('/')
    
    if platform == 'github':
        if 'github.com/' in url:
            parts = url.split('github.com/')[-1].split('/')
            return parts[0] if parts[0] else None
    
    elif platform == 'linkedin':
        if 'linkedin.com/in/' in url:
            parts = url.split('linkedin.com/in/')[-1].split('/')
            return parts[0] if parts[0] else None
    
    elif platform == 'leetcode':
        if 'leetcode.com/' in url:
            parts = url.split('leetcode.com/')[-1].split('/')
            username = parts[1] if len(parts) > 1 and parts[0] == 'u' else parts[0]
            return username if username else None
    
    elif platform == 'codeforces':
        if 'codeforces.com/profile/' in url:
            parts = url.split('codeforces.com/profile/')[-1].split('/')
            return parts[0] if parts[0] else None
    
    return None


def generate_row_identifier(row, index, header_map):
    """Generate row identifier with RollNo fallback logic."""
    rollno_key = header_map.get('rollno')
    github_key = header_map.get('githuburl')
    linkedin_key = header_map.get('linkedinurl')
    
    rollno = row.get(rollno_key) if rollno_key else None
    if rollno and pd.notna(rollno) and str(rollno).strip():
        return str(rollno).strip()
    
    github_url = row.get(github_key) if github_key else None
    github_username = extract_identifier_from_url(sanitize_url(github_url), 'github')
    if github_username:
        return github_username
    
    linkedin_url = row.get(linkedin_key) if linkedin_key else None
    linkedin_slug = extract_identifier_from_url(sanitize_url(linkedin_url), 'linkedin')
    if linkedin_slug:
        return linkedin_slug
    
    return f"row_{index}"
