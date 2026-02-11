"""
Smart input validation logic for Placement Profile Enricher.
"""
import pandas as pd
import re

def validate_excel(file):
    errors = []
    if not file:
        errors.append("No file provided.")
        return errors
    if not file.filename.lower().endswith('.xlsx'):
        errors.append("File must be an .xlsx Excel file.")
        return errors
    try:
        df = pd.read_excel(file)
    except Exception as e:
        errors.append(f"Failed to read Excel: {e}")
        return errors
    # Normalize headers
    headers = [str(h).strip().lower() for h in df.columns]
    required = ['name', 'leetcode', 'codeforces', 'github']
    for col in required:
        if not any(col in h for h in headers):
            # Allow missing required columns if the field is empty in all rows
            if col not in [h for h in headers]:
                errors.append(f"Missing required column: {col}")
        # Remove whitespace and check for empty rows
        df = df.astype(str).apply(lambda x: x.str.strip() if x.dtype == "object" else x)
        if df.isnull().all(axis=1).any() or (df == '').all(axis=1).any():
            errors.append("File contains completely empty rows.")
        # URL checks (only if not empty)
        url_cols = [c for c in df.columns if any(u in c.lower() for u in ['leetcode', 'codeforces', 'github', 'linkedin'])]
        for col in url_cols:
            for idx, val in enumerate(df[col]):
                if val and str(val).strip() != '' and not re.match(r'^https?://', str(val)):
                    errors.append(f"Row {idx+2} in {col}: URL must start with http or https.")
        # Duplicate URL detection (ignore empty)
        for col in url_cols:
            vals = df[col].dropna().astype(str).str.strip().tolist()
            dups = set([v for v in vals if v and vals.count(v) > 1])
            for dup in dups:
                errors.append(f"Duplicate URL in {col}: {dup}")
