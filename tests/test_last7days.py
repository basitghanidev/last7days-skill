"""Tests for last7days. No network in tests. All data is saved here."""

import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..",
                                "skills", "last7days", "scripts"))

import last7days

SINCE = last7days.datetime(2026, 11, 26, tzinfo=last7days.timezone.utc)

HN_DATA = {"hits": [
    {"title": "Big story", "points": 95, "num_comments": 88,
     "url": "https://example.com/big", "created_at": "2026-11-29T10:00:00Z",
     "objectID": "1"},
    {"title": "Small story", "points": 5, "num_comments": 1,
     "url": "https://example.com/small", "created_at": "2026-11-29T10:00:00Z",
     "objectID": "2"},
    {"title": "Old story", "points": 500, "num_comments": 9,
     "url": "https://example.com/old", "created_at": "2026-10-01T10:00:00Z",
     "objectID": "3"},
]}

POLY_DATA = {"events": [
    {"title": "Best lab?", "slug": "best-lab",
     "markets": [{"question": "Will X be the best lab?",
                  "outcomes": '["Yes", "No"]',
                  "outcomePrices": '["0.93", "0.07"]',
                  "volume24hr": "922.458098"}]},
    {"title": "No market here", "slug": "empty", "markets": []},
]}

GH_DATA = {"items": [
    {"full_name": "a/new-repo", "stargazers_count": 100,
     "description": "A new tool", "html_url": "https://github.com/a/new-repo",
     "created_at": "2026-12-02T10:00:00Z"},
    {"full_name": "a/old-repo", "stargazers_count": 9000,
     "description": "An old tool", "html_url": "https://github.com/a/old-repo",
     "created_at": "2026-01-01T10:00:00Z"},
]}


class TestLast7Days(unittest.TestCase):
    def test_hn_keeps_only_recent_high_point_stories(self):
        stories = last7days.parse_hn(HN_DATA, SINCE)
        self.assertEqual(len(stories), 1)
        self.assertEqual(stories[0]["title"], "Big story")
        self.assertEqual(stories[0]["points"], 95)

    def test_polymarket_reads_yes_price_as_percent(self):
        markets = last7days.parse_polymarket(POLY_DATA)
        self.assertEqual(len(markets), 1)
        self.assertEqual(markets[0]["chance"], 93.0)
        self.assertIn("polymarket.com/event/best-lab", markets[0]["url"])

    def test_github_keeps_only_recent_repos(self):
        repos = last7days.parse_github(GH_DATA, SINCE)
        self.assertEqual(len(repos), 1)
        self.assertEqual(repos[0]["name"], "a/new-repo")
        self.assertEqual(repos[0]["stars"], 100)

    def test_brief_lists_failed_sources_plainly(self):
        brief = last7days.build_brief("Python", [], [], [], ["Hacker News"])
        text = last7days.format_brief(brief)
        self.assertIn("Hacker News: could not check", text)
        self.assertIn("No betting market found", text)

    def test_is_recent_uses_the_7_day_window(self):
        self.assertTrue(last7days.is_recent("2026-12-01T00:00:00Z", SINCE))
        self.assertFalse(last7days.is_recent("2026-11-01T00:00:00Z", SINCE))
        self.assertFalse(last7days.is_recent("not a date", SINCE))


if __name__ == "__main__":
    unittest.main()
