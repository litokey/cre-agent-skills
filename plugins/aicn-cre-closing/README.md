# CRE Closing and 1031 Exchanges

Commercial real estate closing for Claude: deal-specific closing checklists, closing coordination, funds flow and settlement statements, and Section 1031 exchange planning. Every skill adapts to multifamily, commercial and mixed-use properties, including event venues, kitchens, short-term rentals, owner-occupied units and ground-leased land.

This plugin is part of [CRE Agent Skills](https://github.com/ahacker-1/cre-agent-skills), an open-source library of commercial real estate skills by The AI Consulting Network. The `cre-closing` pack moved here from `aicn-cre-financing-legal-closing` in version 1.10.0, when that plugin reached the directory's size limit.

## What's included

| Skill | What it covers |
|---|---|
| `cre-closing` | Closing checklist builder, closing coordinator, funds flow manager, Section 1031 exchange coordinator |

## Install

```
/plugin install aicn-cre-closing --marketplace ahacker-1/cre-agent-skills
```

## How to use it

- "Build the closing checklist for a mixed-use building with an event hall, a short-term rental and an owner unit."
- "Build the closing checklist; here is where we stand on each workstream."
- "Prepare the funds flow memo from these deal terms."
- "Plan a 1031 exchange: here is the sale price, basis, debt and two replacement candidates."

In Claude Code you can also call the pack directly: `/aicn-cre-closing:cre-closing`.

## What the plugin runs

Nothing beyond Claude itself. Every file is plain markdown instructions and reference material. No MCP servers, hooks, scripts, commands, network requests, API keys, or stored data.

## Disclaimer

These skills are educational and informational tools, not production software, and nothing they produce is financial, investment, legal or tax advice. Exchange and closing conclusions belong to your CPA, attorney, qualified intermediary and lender. See the full [DISCLAIMER](https://github.com/ahacker-1/cre-agent-skills/blob/main/DISCLAIMER.md).

## Source and license

Built and maintained by Avi Hacker, J.D. of [The AI Consulting Network](https://www.theaiconsultingnetwork.com). Licensed under the Apache License 2.0; see `LICENSE` and `NOTICE` in this folder.
