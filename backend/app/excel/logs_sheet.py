"""Logs sheet generation utilities."""

import pandas as pd


LOG_COLUMNS = ['Timestamp', 'Row_ID', 'Platform', 'URL', 'Status', 'Message']


def create_logs_sheet(workbook, logs):
    """Create and populate logs sheet in workbook."""
    if 'Enrich_Logs' in workbook.sheetnames:
        del workbook['Enrich_Logs']
    
    logs_sheet = workbook.create_sheet('Enrich_Logs')
    
    logs_sheet.append(LOG_COLUMNS)
    
    for log in logs:
        logs_sheet.append([
            log.get('timestamp', ''),
            log.get('row_id', ''),
            log.get('platform', ''),
            log.get('url', ''),
            log.get('status', ''),
            log.get('message', '')
        ])
    
    return logs_sheet
