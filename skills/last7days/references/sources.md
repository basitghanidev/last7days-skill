# Sources

last7days uses 3 free sources only. No keys, no logins, no accounts.
Each one is a public JSON API that a beginner can open in a browser.

## 1. Hacker News

Address:
`https://hn.algolia.com/api/v1/search?query=<topic>&tags=story&numericFilters=created_at_i><7-days-ago>&hitsPerPage=10`

- What it tells you: what developers are arguing about.
- How it ranks: this address returns the top stories first,
  so the highest point stories in the last 7 days come first.
  Do not use `search_by_date` here, it returns the newest
  stories first, and new stories have almost no points yet.
- Limit: 10,000 requests per hour per IP address.
- Keep: top 5 stories with 20 points or more.
- If it fails: say "Hacker News: could not check" and keep
  the other two sources.

## 2. Polymarket

Address:
`https://gamma-api.polymarket.com/public-search?q=<topic>&events_status=active`

- What it tells you: what people bet real money on.
- How to read it: each event has a list of markets. Take the
  first market. Its `outcomes` list is `["Yes", "No"]` and its
  `outcomePrices` list is the price of each outcome, as text.
  The Yes price times 100 is the % chance. Example: a Yes
  price of 0.93 means a 93.0% chance.
- Do not use `/markets?search=` because that address ignores
  the search word. Use `/public-search`.
- Limit: no key, no paid tier. Be polite, one call per run.
- If it fails: say "Polymarket: could not check" and keep
  the other two sources.
- If a topic has no market: that is normal. Most topics have
  no betting market. Write "No betting market found for
  this topic." Do not force it.

## 3. GitHub

Address:
`https://api.github.com/search/repositories?q=<topic>+created:><date>&sort=stars&order=desc&per_page=5`

- What it tells you: what builders shipped this week.
- How it ranks: repos created in the last 7 days, most
  stars first. `<date>` is the date 7 days ago, like
  2026-11-26.
- You must send a `User-Agent` header, or GitHub will
  refuse the call. Any short name is fine, for example
  `last7days-skill/1.0`.
- Limit: 60 requests per hour per IP address without a key.
  One run uses 1 call, so a single user is fine. A free
  token raises the limit to 5,000 per hour, but it is not
  needed for v1.
- If it fails: say "GitHub: could not check" and keep
  the other two sources.

## What is NOT in v1, on purpose

- Reddit: its free access is closing, and its API returned
  errors in checks on 3 December 2026. It is not a stable
  free source for a beginner tool.
- X, YouTube, TikTok: they need keys, logins, or paid
  accounts. A beginner should not need those to try it.
