# CRE Leasing

Commercial leasing for Claude: lease proposals and LOIs, net effective rent comparison, renew vs trade-out decisions, negotiation plans, lease option design, and review of specialty occupancy agreements for event venues, shared kitchens, short-term rentals and owner-occupied units.

This plugin is one of nine from [CRE Agent Skills](https://github.com/ahacker-1/cre-agent-skills), an open-source library of commercial real estate skills by The AI Consulting Network. The skill pack below has an entry skill that reads your request and routes it to the right specialist. The specialist instructions and the reference knowledge bases they cite ship inside the pack.

## What's included

| Skill | What it covers |
|---|---|
| `cre-leasing` | Proposal / LOI, net effective rent, renew vs trade-out, negotiation, lease options, specialty use agreements |

## Install

Add it from Claude's plugin directory, or install it in Claude Code from the repository:

```
/plugin install aicn-cre-leasing --marketplace ahacker-1/cre-agent-skills
```

## How to use it

Ask Claude about the deal in front of you and it picks the matching skill. Example prompts:

- "Compare these three lease proposals on net effective rent at an 8% discount rate."
- "Should we renew this tenant at $18/SF or let the suite roll?"
- "Review our event hall rental agreement and STR setup before we underwrite that income."

In Claude Code you can also call the pack directly, such as `/aicn-cre-leasing:cre-leasing`.

## What the plugin runs

Nothing beyond Claude itself. Every file is plain markdown instructions and reference material. The plugin has no MCP servers, hooks, scripts or commands, makes no network requests, needs no API keys, and stores no data.

## Disclaimer

These skills are educational and informational tools, not production software, and nothing they produce is financial, investment, legal or tax advice. Consult qualified professionals before you rely on an analysis. See the full [DISCLAIMER](https://github.com/ahacker-1/cre-agent-skills/blob/main/DISCLAIMER.md).

## Source and license

Built and maintained by Avi Hacker, J.D. of [The AI Consulting Network](https://www.theaiconsultingnetwork.com). Several workflows are adapted from [mariourquia/cre-skills-plugin](https://github.com/mariourquia/cre-skills-plugin) by Mario Urquia. Licensed under the Apache License 2.0; see `LICENSE` and `NOTICE` in this folder.
