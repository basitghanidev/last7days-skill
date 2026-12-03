# last7days

What are people saying about X in the last 7 days, in plain English?

last30days searches 30 sources and needs keys for most of them.
This searches 3 sources that need no keys at all: Hacker News,
Polymarket, and GitHub. It writes you a 1 page brief in plain
English, in under 30 seconds.

No keys. No logins. No Reddit, X, YouTube or TikTok. If a source
is down, it tells you.

## Install

```bash
npx skills add basitghanidev/last7days-skill --skill last7days -g
```

Then use it in any agent that reads skills, for example Claude
Code, Codex, Cursor, GitHub Copilot, or Gemini CLI:

```
/last7days AI agents
/last7days Claude Code
```

No Node.js? Copy the skill folder by hand to
`~/.claude/skills/last7days` (Codex: `~/.agents/skills/last7days`).

Try it without an agent:

```bash
python3 skills/last7days/scripts/last7days.py "AI agents"
python3 skills/last7days/scripts/last7days.py "AI agents" --json
```

## Example brief (real output, 3 December 2026)

Shortened from the full run. See
`skills/last7days/examples/example-ai-agents.md` for the full brief.

```text
Last 7 days: AI agents
From 2026-11-26 to 2026-12-03

In one sentence:
This week, developers talked most about: Crowdsourcing AI Agents to Solve P Equals NP.

What developers are saying (Hacker News):
- Crowdsourcing AI Agents to Solve P Equals NP (95 points, 88 comments, 2026-11-29)
- AI agents now control part of DeepMind's compute for Gemini experiments (56 points, 28 comments, 2026-11-27)

What the money says (Polymarket):
- Will Anthropic have the best AI Agent at the end of December 2026? (93.0% chance, 24h volume 922.46)

What builders shipped (GitHub):
- wrong-nebula/forma (2706 stars, 2026-12-02) A 1.2 MB pure-Rust rewrite of headless Blender built for AI agents

What I could not check:
- Nothing. All 3 sources worked.
```

## How it works

1. You type a topic.
2. The script calls 3 free public APIs, one call each:
   Hacker News, Polymarket, GitHub. All last 7 days only.
3. It writes a brief with 5 sections: one sentence, what
   developers are saying, what the money says, what builders
   shipped, and what to watch next. Every claim has a link
   and a date. Max 5 items per source.

## Files

- `skills/last7days/SKILL.md` - instructions for the agent.
- `skills/last7days/scripts/last7days.py` - the script, Python
  3.9 or newer, standard library only, about 230 lines.
- `skills/last7days/references/sources.md` - the 3 API
  addresses, limits, and what to do when one fails.
- `skills/last7days/examples/example-ai-agents.md` - a full
  real brief.
- `tests/test_last7days.py` - 5 tests, no network in tests.

## Test it

```bash
python -m unittest discover -s tests -v
```

## License

MIT. Anyone can use it and share it. See `LICENSE`.
