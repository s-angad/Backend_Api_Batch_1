"""
Candidate scoring logic for Placement Profile Enricher.
"""

def map_codeforces_score(rating):
    if rating is None:
        return 10
    if rating < 1200:
        return 20
    if 1200 <= rating <= 1399:
        return 40
    if 1400 <= rating <= 1599:
        return 60
    if 1600 <= rating <= 1899:
        return 75
    if 1900 <= rating <= 2099:
        return 85
    if rating >= 2100:
        return 95
    return 10

def calc_leetcode_score(rank, total_participants):
    if not rank or not total_participants or total_participants <= 0:
        return 10
    percentile = (1 - (rank / total_participants)) * 100
    percentile = max(0, min(100, percentile))
    return round(percentile, 2)

def calc_github_score(commits_12mo, public_repos):
    commit_score = min((commits_12mo or 0) / 500 * 70, 70)
    repo_score = min((public_repos or 0) / 50 * 30, 30)
    return round(commit_score + repo_score, 2)

def calc_final_score(codeforces_score, leetcode_score, github_score):
    final = 0.4 * codeforces_score + 0.3 * leetcode_score + 0.3 * github_score
    return round(final, 2)

def classify_tier(final_score):
    if final_score >= 80:
        return "Tier A (Strong Hire)"
    if 60 <= final_score < 80:
        return "Tier B (Good Candidate)"
    if 40 <= final_score < 60:
        return "Tier C (Moderate)"
    return "Tier D (Needs Review)"
