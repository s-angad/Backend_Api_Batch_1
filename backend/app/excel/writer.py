"""Excel file writer utilities."""

import pandas as pd
from openpyxl import load_workbook
from app.excel.logs_sheet import create_logs_sheet
import io



ENRICHED_COLUMNS = [
    'LC_Global_Contest_Rank',
    'CF_Rating',
    'Photos_Path',
    'GH_Commits_12mo',
    'GH_Public_Repos',
    'Codeforces_Score',
    'LeetCode_Score',
    'GitHub_Score',
    'Final_Placement_Score',
    'Auto_Rank',
    'Candidate_Tier'
]


def write_enriched_excel(original_df, enriched_data, logs):
    """Write enriched data to Excel file in memory, with new scoring columns."""
    enriched_df = original_df.copy()
    # Add all new columns
    for col in ENRICHED_COLUMNS:
        col_key = col.lower().replace('_', '').replace(' ', '_')
        enriched_df[col] = [row.get(col_key, 'N/A') for row in enriched_data]
    output = io.BytesIO()
    with pd.ExcelWriter(output, engine='openpyxl') as writer:
        enriched_df.to_excel(writer, sheet_name='Sheet1', index=False)
    output.seek(0)
    workbook = load_workbook(output)
    create_logs_sheet(workbook, logs)
    final_output = io.BytesIO()
    workbook.save(final_output)
    final_output.seek(0)
    return final_output
