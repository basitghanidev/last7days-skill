"""last7days: what are people saying about a topic in the last 7 days?

Free sources only, no keys, no logins. Hacker News, Polymarket
and GitHub. Python 3.9 or newer, standard library only.

Run it:
    python3 last7days.py "AI agents"
    python3 last7days.py "Claude Code" --json

Exit code 0 means the script ran. It is 0 even if one source
failed, because the brief says which source could not be checked.
"""

import json
import sys
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime, timedelta, timezone

DAYS = 7
MAX_ITEMS = 5
MIN_HN_POINTS = 20
USER_AGENT = "last7days-skill/1.0 (free, no key)"
HN_URL = "https://hn.algolia.com/api/v1/search"
POLY_URL = "https://gamma-api.polymarket.com/public-search"
GH_URL = "https://api.github.com/search/repositories"

def fetch_json(url):
    """Get one URL and return the JSON as a dict. Raises on failure."""
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    with urllib.request.urlopen(req, timeout=20) as resp:
        return json.loads(resp.read().decode("utf-8"))

def cutoff_time():
    """Return the start of the last 7 days, as a datetime."""
    return datetime.now(timezone.utc) - timedelta(days=DAYS)

def is_recent(date_text, since):
    """Return True if an ISO date is inside the last 7 days."""
    if not date_text:
        return False
    try:
        when = datetime.fromisoformat(date_text.replace("Z", "+00:00"))
    except ValueError:
        return False
    return when >= since

def fmt_num(value):
    """Format a number short, without long float tails like 922.458098."""
    try:
        num = float(value)
    except (TypeError, ValueError):
        return str(value)
    return ("%.2f" % num).rstrip("0").rstrip(".")

def parse_hn(data, since):
    """Turn Hacker News JSON into a short list of stories."""
    stories = []
    for hit in data.get("hits", []):
        if not is_recent(hit.get("created_at"), since):
            continue
        if int(hit.get("points") or 0) < MIN_HN_POINTS:
            continue
        url = hit.get("url") or "https://news.ycombinator.com/item?id=" + str(hit.get("objectID"))
        stories.append({"title": hit.get("title") or "(no title)", "points": int(hit.get("points") or 0),
                        "comments": int(hit.get("num_comments") or 0), "url": url,
                        "date": (hit.get("created_at") or "")[:10]})
    stories.sort(key=lambda s: s["points"], reverse=True)
    return stories[:MAX_ITEMS]

def fetch_hn(topic, since):
    """Fetch Hacker News stories about the topic from the last 7 days."""
    query = urllib.parse.quote_plus(topic)
    filt = urllib.parse.quote("created_at_i>" + str(int(since.timestamp())), safe="")
    url = HN_URL + "?query=" + query + "&tags=story&numericFilters=" + filt + "&hitsPerPage=10"
    return parse_hn(fetch_json(url), since)

def parse_polymarket(data):
    """Turn Polymarket JSON into a short list of markets."""
    markets = []
    for event in data.get("events", [])[:MAX_ITEMS]:
        items = event.get("markets") or []
        if not items:
            continue
        market = items[0]
        try:
            outcomes = json.loads(market.get("outcomes") or "[]")
            prices = json.loads(market.get("outcomePrices") or "[]")
            chance = round(float(prices[0]) * 100, 1)
        except (ValueError, IndexError, TypeError):
            continue
        markets.append({"question": market.get("question") or event.get("title", ""),
                        "chance": chance, "yes_label": outcomes[0] if outcomes else "Yes",
                        "volume_24h": fmt_num(market.get("volume24hr") or "0"),
                        "url": "https://polymarket.com/event/" + str(event.get("slug", ""))})
    return markets

def fetch_polymarket(topic):
    """Fetch Polymarket markets about the topic. No key needed."""
    url = POLY_URL + "?q=" + urllib.parse.quote_plus(topic) + "&events_status=active"
    return parse_polymarket(fetch_json(url))

def parse_github(data, since):
    """Turn GitHub JSON into a short list of repos."""
    repos = []
    for item in data.get("items", [])[:MAX_ITEMS]:
        if not is_recent(item.get("created_at"), since):
            continue
        repos.append({"name": item.get("full_name") or item.get("name", ""),
                      "stars": int(item.get("stargazers_count") or 0),
                      "description": item.get("description") or "(no description)",
                      "url": item.get("html_url") or "", "date": (item.get("created_at") or "")[:10]})
    repos.sort(key=lambda r: r["stars"], reverse=True)
    return repos

def fetch_github(topic, since):
    """Fetch GitHub repos about the topic created in the last 7 days."""
    query = urllib.parse.quote_plus(topic + " created:>" + since.date().isoformat())
    url = GH_URL + "?q=" + query + "&sort=stars&order=desc&per_page=" + str(MAX_ITEMS)
    return parse_github(fetch_json(url), since)

def one_sentence(topic, hn, poly, gh):
    """Write one plain sentence that sums up the week."""
    if hn:
        return "This week, developers talked most about: " + hn[0]["title"] + "."
    if gh:
        return "This week, the most starred new repo about " + topic + " is " + gh[0]["name"] + "."
    if poly:
        return "This week, people bet on: " + poly[0]["question"] + "."
    return "Nothing clear stood out about " + topic + " this week."

def watch_next(hn, poly, gh):
    """Write two or three watch lines, only from the items found."""
    lines = []
    if hn:
        lines.append("Watch the top Hacker News story: " + hn[0]["title"] + ".")
    if gh:
        lines.append("Watch the new repo " + gh[0]["name"] + " to see if it keeps gaining stars.")
    if poly:
        lines.append("Watch the market: " + poly[0]["question"] + " (" + str(poly[0]["chance"]) + "% chance).")
    if not lines:
        lines.append("Try a wider topic, or check again in a few days.")
    return lines[:3]

def build_brief(topic, hn, poly, gh, failed):
    """Build the brief as a dict. Failed sources are listed, not hidden."""
    since = cutoff_time()
    return {"topic": topic, "days": DAYS, "from_date": since.date().isoformat(),
            "to_date": datetime.now(timezone.utc).date().isoformat(),
            "summary": one_sentence(topic, hn, poly, gh), "hacker_news": hn,
            "polymarket": poly, "github": gh, "watch_next": watch_next(hn, poly, gh),
            "could_not_check": failed}

def format_brief(brief):
    """Turn the brief dict into plain English text."""
    out = ["Last 7 days: " + brief["topic"],
           "From " + brief["from_date"] + " to " + brief["to_date"], "",
           "In one sentence:", brief["summary"], "",
           "What developers are saying (Hacker News):"]
    if brief["hacker_news"]:
        for item in brief["hacker_news"]:
            out.append("- " + item["title"] + " (" + str(item["points"]) + " points, "
                       + str(item["comments"]) + " comments, " + item["date"] + ") " + item["url"])
    else:
        out.append("- No Hacker News story over 20 points in the last 7 days.")
    out.append("")
    out.append("What the money says (Polymarket):")
    if brief["polymarket"]:
        for item in brief["polymarket"]:
            out.append("- " + item["question"] + " (" + str(item["chance"]) + "% chance, 24h volume "
                       + str(item["volume_24h"]) + ") " + item["url"])
    else:
        out.append("- No betting market found for this topic.")
    out.append("")
    out.append("What builders shipped (GitHub):")
    if brief["github"]:
        for item in brief["github"]:
            out.append("- " + item["name"] + " (" + str(item["stars"]) + " stars, " + item["date"] + ") "
                       + item["description"] + " " + item["url"])
    else:
        out.append("- No new repo about this topic in the last 7 days.")
    out.append("")
    out.append("What to watch next:")
    for line in brief["watch_next"]:
        out.append("- " + line)
    out.append("")
    out.append("What I could not check:")
    if brief["could_not_check"]:
        for name in brief["could_not_check"]:
            out.append("- " + name + ": could not check (source failed).")
    else:
        out.append("- Nothing. All 3 sources worked.")
    return "\n".join(out) + "\n"

def run(topic):
    """Fetch all 3 sources. A failed source is noted, not fatal."""
    since = cutoff_time()
    failed = []
    hn, poly, gh = [], [], []
    for name, func in (("Hacker News", fetch_hn), ("Polymarket", fetch_polymarket),
                       ("GitHub", fetch_github)):
        try:
            result = func(topic, since) if name != "Polymarket" else func(topic)
        except (urllib.error.URLError, ValueError, KeyError, OSError):
            failed.append(name)
            continue
        if name == "Hacker News":
            hn = result
        elif name == "Polymarket":
            poly = result
        else:
            gh = result
    return build_brief(topic, hn, poly, gh, failed)

def main(argv):
    """Run the tool. Usage: last7days.py "<topic>" [--json]."""
    args = [a for a in argv[1:] if a != "--json"]
    if not args:
        print('Usage: python3 last7days.py "<topic>" [--json]')
        return 2
    topic = " ".join(args)
    brief = run(topic)
    if "--json" in argv[1:]:
        print(json.dumps(brief, indent=2))
    else:
        print(format_brief(brief))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
