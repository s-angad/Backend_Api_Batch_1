"""Enrichment orchestrator for coordinating scraping tasks."""


from app.scrapers.leetcode import scrape_leetcode_profile
from app.scrapers.codeforces import scrape_codeforces_profile
from app.scrapers.github import scrape_github_profile
from app.scrapers.linkedin import scrape_linkedin_profile
from app.scheduler import RoundRobinScheduler
from app.log_utils import LogStatus, LogCollector
from app.excel.reader import extract_identifier_from_url
from app.scoring import map_codeforces_score, calc_leetcode_score, calc_github_score, calc_final_score, classify_tier



def enrich_rows(normalized_rows, log_collector):
    """Enrich all rows with scraped data, scoring, tier, and caching."""
    scheduler = RoundRobinScheduler()
    enriched_data = []
    # In-memory caches
    cache = {
        'leetcode': {},
        'codeforces': {},
        'github': {}
    }
    cache_stats = {
        'leetcode_hits': 0, 'leetcode_misses': 0,
        'codeforces_hits': 0, 'codeforces_misses': 0,
        'github_hits': 0, 'github_misses': 0
    }
    tier_counts = {"Tier A (Strong Hire)": 0, "Tier B (Good Candidate)": 0, "Tier C (Moderate)": 0, "Tier D (Needs Review)": 0}
    for row in normalized_rows:
        row_id = row.get('row_id')
        enriched_row = {
            'row_id': row_id,
            'lc_rank': 'N/A',
            'cf_rating': 'N/A',
            'photos_path': 'N/A',
            'gh_commits': 'N/A',
            'gh_repos': 'N/A',
            'codeforces_score': 10,
            'leetcode_score': 10,
            'github_score': 0,
            'final_score': 0,
            'candidate_tier': 'Tier D (Needs Review)'
        }
        # LeetCode scraping with cache
        lc_rank = None
        if row.get('leetcode_url'):
            lc_url = row['leetcode_url']
            if lc_url in cache['leetcode']:
                lc_rank = cache['leetcode'][lc_url]
                cache_stats['leetcode_hits'] += 1
            else:
                username = extract_identifier_from_url(lc_url, 'leetcode')
                if not username:
                    username = lc_url.rstrip('/').split('/')[-1]
                result, error = scheduler.execute_with_retry('leetcode', scrape_leetcode_profile, username)
                if error:
                    log_collector.log_event(row_id, 'LeetCode', lc_url, LogStatus.ERROR, error)
                else:
                    lc_rank = result if result is not None else 'N/A'
                    cache['leetcode'][lc_url] = lc_rank
                    cache_stats['leetcode_misses'] += 1
                    log_collector.log_event(row_id, 'LeetCode', lc_url, LogStatus.SUCCESS, f'Rank: {lc_rank}')
            enriched_row['lc_rank'] = lc_rank
        # Codeforces scraping with cache
        cf_rating = None
        if row.get('codeforces_url'):
            cf_url = row['codeforces_url']
            if cf_url in cache['codeforces']:
                cf_rating = cache['codeforces'][cf_url]
                cache_stats['codeforces_hits'] += 1
            else:
                username = extract_identifier_from_url(cf_url, 'codeforces')
                if not username:
                    username = cf_url.rstrip('/').split('/')[-1]
                result, error = scheduler.execute_with_retry('codeforces', scrape_codeforces_profile, username)
                if error:
                    log_collector.log_event(row_id, 'Codeforces', cf_url, LogStatus.ERROR, error)
                else:
                    cf_rating = result if result is not None else 'N/A'
                    cache['codeforces'][cf_url] = cf_rating
                    cache_stats['codeforces_misses'] += 1
                    log_collector.log_event(row_id, 'Codeforces', cf_url, LogStatus.SUCCESS, f'Rating: {cf_rating}')
            enriched_row['cf_rating'] = cf_rating
        # GitHub scraping with cache
        gh_repos, gh_commits = None, None
        if row.get('github_url'):
            gh_url = row['github_url']
            if gh_url in cache['github']:
                gh_repos, gh_commits = cache['github'][gh_url]
                cache_stats['github_hits'] += 1
            else:
                username = extract_identifier_from_url(gh_url, 'github')
                result, error = scheduler.execute_with_retry('github', scrape_github_profile, username)
                if error:
                    log_collector.log_event(row_id, 'GitHub', gh_url, LogStatus.ERROR, error)
                else:
                    gh_repos, gh_commits = result if result else (None, None)
                    cache['github'][gh_url] = (gh_repos, gh_commits)
                    cache_stats['github_misses'] += 1
                    log_collector.log_event(row_id, 'GitHub', gh_url, LogStatus.SUCCESS, f'Repos: {gh_repos}, Commits: {gh_commits}')
            enriched_row['gh_repos'] = gh_repos
            enriched_row['gh_commits'] = gh_commits
        # LinkedIn scraping (no cache)
        if row.get('linkedin_url'):
            result, error = scheduler.execute_with_retry('linkedin', scrape_linkedin_profile, row['linkedin_url'], row_id)
            if error:
                if 'BLOCKED' in error or 'CAPTCHA' in error:
                    log_collector.log_event(row_id, 'LinkedIn', row['linkedin_url'], LogStatus.BLOCKED, error)
                else:
                    log_collector.log_event(row_id, 'LinkedIn', row['linkedin_url'], LogStatus.ERROR, error)
            else:
                if result:
                    enriched_row['photos_path'] = result
                    log_collector.log_event(row_id, 'LinkedIn', row['linkedin_url'], LogStatus.SUCCESS, f'Photo saved: {result}')
                else:
                    log_collector.log_event(row_id, 'LinkedIn', row['linkedin_url'], LogStatus.ERROR, 'No photo found')
        # Scoring
        codeforces_score = map_codeforces_score(cf_rating) if cf_rating and cf_rating != 'N/A' else 10
        leetcode_score = calc_leetcode_score(lc_rank, 1000000) if lc_rank and lc_rank != 'N/A' else 10  # TODO: replace 1000000 with real total participants if available
        github_score = calc_github_score(gh_commits, gh_repos) if gh_commits and gh_commits != 'N/A' and gh_repos and gh_repos != 'N/A' else 0
        final_score = calc_final_score(codeforces_score, leetcode_score, github_score)
        candidate_tier = classify_tier(final_score)
        enriched_row['codeforces_score'] = codeforces_score
        enriched_row['leetcode_score'] = leetcode_score
        enriched_row['github_score'] = github_score
        enriched_row['final_score'] = final_score
        enriched_row['candidate_tier'] = candidate_tier
        tier_counts[candidate_tier] += 1
        enriched_data.append(enriched_row)
    # Auto-rank
    enriched_data.sort(key=lambda x: x['final_score'], reverse=True)
    for idx, row in enumerate(enriched_data, 1):
        row['auto_rank'] = idx
    return enriched_data, cache_stats, tier_counts
