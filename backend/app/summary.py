"""Summary JSON generation utilities."""

import json


def generate_summary(logs, total_rows, duration_ms):
    """Generate summary JSON from logs."""
    platforms = {
        'leetcode': {'success': 0, 'error': 0, 'errors': []},
        'codeforces': {'success': 0, 'error': 0, 'errors': []},
        'github': {'success': 0, 'error': 0, 'errors': []},
        'linkedin': {'success': 0, 'error': 0, 'errors': []}
    }
    
    for log in logs:
        platform = log['platform'].lower()
        if platform not in platforms:
            continue
        
        status = log['status']
        if status == 'SUCCESS':
            platforms[platform]['success'] += 1
        else:
            platforms[platform]['error'] += 1
            if len(platforms[platform]['errors']) < 3:
                # Extract error type from message
                message = log['message']
                error_type = message.split(':')[0] if ':' in message else message
                platforms[platform]['errors'].append(error_type)
    
    summary = {
        'total_rows': total_rows,
        'total_duration_ms': duration_ms,
        'platforms': {}
    }
    
    for platform, stats in platforms.items():
        total = stats['success'] + stats['error']
        success_rate = stats['success'] / total if total > 0 else 0.0
        
        summary['platforms'][platform] = {
            'success_rate': round(success_rate, 2),
            'error_count': stats['error'],
            'sample_errors': list(set(stats['errors']))  # Remove duplicates
        }
    
    return summary


def summary_to_json(summary):
    """Convert summary dict to JSON string."""
    return json.dumps(summary, indent=2)
