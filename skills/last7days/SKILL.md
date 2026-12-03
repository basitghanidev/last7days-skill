---
name: last7days
description: What are people saying about a topic in the last 7 days, in plain English? Searches Hacker News, Polymarket and GitHub, free, no keys, no logins. Use when the user asks what happened this week, what people think of something, whether a tool or topic is still worth it, or before a meeting. Use when they say "last 7 days", "this week", "what are people saying", or "/last7days <topic>".
license: MIT
---

# Last 7 Days

## What this does

One topic in, one page out. The skill asks three free sources
what happened in the last 7 days, and writes a short brief in
plain English:

- What happened, in one sentence.
- What developers are saying, from Hacker News.
- What the money says, from Polymarket.
- What builders shipped, from GitHub.
- What to watch next.

Every claim has a link and a date. No keys. No logins.
No Reddit, X, YouTube or TikTok in v1, on purpose.
If a source is down, the brief says so in plain English
instead of pretending it worked.

## When to use

Use this skill when the user asks:

- "What happened this week about X?"
- "What do people think of X?"
- "Is X still worth it now?"
- "What are people saying about X?"
- Before a meeting, before a sales call, before you build
  something, to know what people said this week.
- When they type `/last7days <topic>`, for example
  `/last7days Claude Code` or `/last7days AI agents`.

## When NOT to use

Do NOT use this skill when:

- The user asks for history older than 7 days. Say so in
  plain words, and suggest a 30 day research tool instead.
- The user asks for one fact or a definition. Just answer
  it, do not run a full brief.
- The user asks for X, TikTok, or YouTube. Say those need
  keys and are not in this skill, then run the brief with
  the 3 free sources only.
- The user asks about code in their own files. That is a
  different job, use a code tool instead.

## How to run it (always run the script, do not guess)

1. Run the script, with the topic in quotes:
   `python3 <skill-dir>/scripts/last7days.py "<topic>"`
   It needs Python 3.9 or newer. Standard library only.
   No pip install. It takes under 30 seconds.
2. The script calls, in order: Hacker News (top 5 stories,
   20 points or more), Polymarket (top 5 markets, if any),
   GitHub (top 5 repos created in the last 7 days).
   One call per source. If a source fails, the script keeps
   the other two and says which one failed.
3. Write the brief from the script output only. Never invent
   a quote, a number, or a link. If the script output has
   no item for a section, use the "no results" line below.
4. For machine use, add `--json` to get the same brief as
   JSON: `python3 <skill-dir>/scripts/last7days.py "<topic>" --json`

## The brief (always this shape, plain English, short sentences)

- **In one sentence:** what happened this week.
- **What developers are saying:** 3 to 5 Hacker News items.
  Title, points, comments, link, date. One line each, in
  plain words. If none: "No Hacker News story over 20
  points in the last 7 days."
- **What the money says:** Polymarket markets, if any.
  Question, % chance, 24h volume, link. If none: "No
  betting market found for this topic."
- **What builders shipped:** GitHub repos. Name, stars,
  what it does in one line, link. If none: "No new repo
  about this topic in the last 7 days."
- **What to watch next:** 2 or 3 lines, only from the items
  above. Do not add new facts here.
- **What I could not check:** name any source that failed,
  in one line. Never hide it. If all 3 worked, write:
  "Nothing. All 3 sources worked."

## Rules

- Only the last 7 days. Drop anything older, even if it
  is interesting. The date window is in the script output.
- Max 5 items per source. Short beats complete.
- Plain English. No jargon. If a word needs explaining,
  explain it in the same sentence.
- Never change the topic, never add a source, never invent
  a result. If you do not know, say you do not know.
- Keep every link from the script output. Do not shorten
  links, and do not guess a link.
- If Polymarket has no market for the topic, that is normal.
  Most topics have no betting market. Say so, and move on.

## Setup

There is no setup. No keys, no logins, no accounts.

Install it with one command:

```
npx skills add basitghanidev/last7days-skill --skill last7days -g
```

Then use it in any agent that reads skills, for example
Claude Code, Codex, Cursor, GitHub Copilot, or Gemini CLI.

No Node.js? Copy the folder by hand instead:

```
# Claude Code
cp -r skills/last7days ~/.claude/skills/last7days
# Codex
cp -r skills/last7days ~/.agents/skills/last7days
# Cursor
cp -r skills/last7days ~/.cursor/skills/last7days
```

Test it without an agent:

```
python3 skills/last7days/scripts/last7days.py "AI agents"
```

## Files in this skill

- `SKILL.md` - this file, the instructions for the agent.
- `scripts/last7days.py` - the script that calls the 3 APIs.
- `references/sources.md` - the 3 API addresses, limits,
  and what to do when one fails.
- `examples/example-ai-agents.md` - a full real brief.

## Example

User: `/last7days AI agents`

Brief starts: "This week, developers talked most about:
Crowdsourcing AI Agents to Solve P Equals NP."
Then 5 Hacker News stories, 5 Polymarket markets, and
5 new GitHub repos, each with a link and a date.
See `examples/example-ai-agents.md` for a full real brief.
