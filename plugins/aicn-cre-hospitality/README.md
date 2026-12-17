# CRE Hospitality

Hospitality real estate analysis for Claude: short-term rental (STR) revenue models and permit screens, event venue underwriting, USALI-based hotel underwriting, franchise and management agreement review, and lender fit for hotels, inns, STR properties and mixed-use assets with nightly or event income.

This plugin is one of the plugins from [CRE Agent Skills](https://github.com/ahacker-1/cre-agent-skills), an open-source library of commercial real estate skills by The AI Consulting Network. The skill pack below has an entry skill that reads your request and routes it to the right specialist. The specialist instructions and the reference knowledge bases they cite ship inside the pack.

## What's included

| Skill | What it covers |
|---|---|
| `cre-hospitality` | STR revenue model, STR permit screen, event venue revenue, hotel underwriting, franchise and management agreements, hospitality financing fit |

## Install

Add it from Claude's plugin directory, or install it in Claude Code from the repository:

```
/plugin install aicn-cre-hospitality --marketplace ahacker-1/cre-agent-skills
```

## How to use it

Ask Claude about the deal in front of you and it picks the matching skill. Example prompts:

- "Build an STR model for these four units with a long-term rental fallback."
- "Can we legally run STRs at this St. Louis address? Screen it."
- "Underwrite this 110-key select-service hotel with the PIP."
- "Underwrite the event hall's bookings and tell me what licenses the income depends on."

In Claude Code you can also call the pack directly, such as `/aicn-cre-hospitality:cre-hospitality`.

## What the plugin runs

Nothing beyond Claude itself. Every file is plain markdown instructions and reference material. The plugin has no MCP servers, hooks, scripts or commands, makes no network requests, needs no API keys, and stores no data.

## Disclaimer

These skills are educational and informational tools, not production software, and nothing they produce is financial, investment, legal or tax advice. Consult qualified professionals before you rely on an analysis. See the full [DISCLAIMER](https://github.com/ahacker-1/cre-agent-skills/blob/main/DISCLAIMER.md).

## Source and license

Built and maintained by Avi Hacker, J.D. of [The AI Consulting Network](https://www.theaiconsultingnetwork.com). Licensed under the Apache License 2.0; see `LICENSE` and `NOTICE` in this folder.
