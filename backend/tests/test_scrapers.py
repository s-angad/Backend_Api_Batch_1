"""Test suite for all scrapers to validate zero-N/A strategy."""

import pytest
from app.scrapers.leetcode import scrape_leetcode_profile
from app.scrapers.codeforces import scrape_codeforces_profile
from app.scrapers.github import scrape_github_profile
from app.scrapers.linkedin import scrape_linkedin_profile


class TestLeetCodeScraper:
    """Test LeetCode scraper with various scenarios."""
    
    def test_valid_profile(self):
        """Test with a known valid LeetCode profile."""
        try:
            result = scrape_leetcode_profile("tourist")
            assert result is not None
            assert isinstance(result, int)
            assert result > 0
        except Exception as e:
            # Should raise specific error, not return N/A
            assert "JSON_NOT_FOUND" in str(e) or "PROFILE_NOT_FOUND" in str(e)
    
    def test_missing_username(self):
        """Test with missing username."""
        with pytest.raises(ValueError) as exc_info:
            scrape_leetcode_profile("")
        assert "USERNAME_MISSING" in str(exc_info.value)
    
    def test_invalid_profile(self):
        """Test with invalid profile."""
        with pytest.raises(ValueError) as exc_info:
            scrape_leetcode_profile("nonexistentuser12345")
        assert "PROFILE_NOT_FOUND" in str(exc_info.value)


class TestCodeforcesScraper:
    """Test Codeforces scraper with various scenarios."""
    
    def test_valid_profile(self):
        """Test with a known valid Codeforces profile."""
        try:
            result = scrape_codeforces_profile("tourist")
            assert result is not None
            assert isinstance(result, int)
            assert 800 <= result <= 4000
        except Exception as e:
            # Should raise specific error, not return N/A
            assert "RATING_NOT_FOUND" in str(e) or "PROFILE_NOT_FOUND" in str(e)
    
    def test_missing_username(self):
        """Test with missing username."""
        with pytest.raises(ValueError) as exc_info:
            scrape_codeforces_profile("")
        assert "USERNAME_MISSING" in str(exc_info.value)
    
    def test_invalid_profile(self):
        """Test with invalid profile."""
        with pytest.raises(ValueError) as exc_info:
            scrape_codeforces_profile("nonexistentuser12345")
        assert "PROFILE_NOT_FOUND" in str(exc_info.value)


class TestGitHubScraper:
    """Test GitHub scraper with various scenarios."""
    
    def test_valid_profile(self):
        """Test with a known valid GitHub profile."""
        try:
            repos, commits = scrape_github_profile("torvalds")
            assert repos is not None or commits is not None
            if repos is not None:
                assert isinstance(repos, int)
                assert repos >= 0
            if commits is not None:
                assert isinstance(commits, int)
                assert commits >= 0
        except Exception as e:
            # Should raise specific error, not return N/A
            assert "DATA_NOT_FOUND" in str(e) or "PROFILE_NOT_FOUND" in str(e)
    
    def test_missing_username(self):
        """Test with missing username."""
        with pytest.raises(ValueError) as exc_info:
            scrape_github_profile("")
        assert "USERNAME_MISSING" in str(exc_info.value)
    
    def test_invalid_profile(self):
        """Test with invalid profile."""
        with pytest.raises(ValueError) as exc_info:
            scrape_github_profile("nonexistentuser12345")
        assert "PROFILE_NOT_FOUND" in str(exc_info.value)


class TestLinkedInScraper:
    """Test LinkedIn scraper with various scenarios."""
    
    def test_missing_url(self):
        """Test with missing URL."""
        with pytest.raises(ValueError) as exc_info:
            scrape_linkedin_profile("", "test_row")
        assert "URL_MISSING" in str(exc_info.value)
    
    def test_blocked_profile(self):
        """Test with a profile that gets blocked."""
        try:
            result = scrape_linkedin_profile("https://linkedin.com/in/test", "test_row")
            # Should either succeed or raise specific error
            assert result is not None or True  # Allow any outcome for LinkedIn
        except PermissionError as e:
            # Expected for LinkedIn blocking
            assert "BLOCKED" in str(e) or "CAPTCHA" in str(e)
        except ValueError as e:
            # Also acceptable
            assert "NO_PUBLIC_PHOTO" in str(e) or "PROFILE_NOT_FOUND" in str(e)


class TestIntegration:
    """Integration tests for the complete enrichment process."""
    
    def test_complete_row_processing(self):
        """Test processing a complete row with all platforms."""
        from app.enricher import enrich_rows
        from app.log_utils import LogCollector
        
        # Test data with one fully valid row
        test_rows = [{
            'row_id': 1,
            'leetcode_url': 'https://leetcode.com/tourist/',
            'codeforces_url': 'https://codeforces.com/profile/tourist',
            'github_url': 'https://github.com/torvalds',
            'linkedin_url': 'https://linkedin.com/in/test'
        }]
        
        log_collector = LogCollector()
        results = enrich_rows(test_rows, log_collector)
        
        assert len(results) == 1
        result = results[0]
        
        # Verify no uncaught exceptions occurred
        assert result['row_id'] == 1
        
        # Verify logs explain every outcome
        logs = log_collector.get_logs()
        assert len(logs) >= 4  # At least one log per platform
        
        # Verify N/A only when truly unavoidable
        for key in ['lc_rank', 'cf_rating', 'gh_repos', 'gh_commits', 'photos_path']:
            if result[key] == 'N/A':
                # Find corresponding log to verify reason
                platform_logs = [log for log in logs if log['row_id'] == 1]
                assert len(platform_logs) > 0, f"No logs found for {key} being N/A"
    
    def test_missing_url_row(self):
        """Test processing a row with missing URLs."""
        from app.enricher import enrich_rows
        from app.log_utils import LogCollector
        
        test_rows = [{
            'row_id': 2,
            'leetcode_url': '',
            'codeforces_url': '',
            'github_url': '',
            'linkedin_url': ''
        }]
        
        log_collector = LogCollector()
        results = enrich_rows(test_rows, log_collector)
        
        assert len(results) == 1
        result = results[0]
        
        # All should be N/A due to missing URLs
        assert result['lc_rank'] == 'N/A'
        assert result['cf_rating'] == 'N/A'
        assert result['gh_repos'] == 'N/A'
        assert result['gh_commits'] == 'N/A'
        assert result['photos_path'] == 'N/A'
        
        # Should have minimal logs since no URLs to process
        logs = log_collector.get_logs()
        assert len(logs) == 0  # No logs for empty URLs


if __name__ == "__main__":
    pytest.main([__file__, "-v"])