# mAIstro OS

mAIstro OS is a privacy-first starter workspace for using AI agents to run projects, make decisions, and automate repeatable work without requiring a technical background.

Start with [START-HERE.md](START-HERE.md). It takes about ten minutes and does not require an API key.

## What is included

- A clean operating structure for context, projects, plans, outputs, and reference material
- 25 Codex-native skills for setup, daily operation, planning, implementation, business, content, design, and safe sharing
- Direct skill invocation through `$skill-name` or plain-language requests
- Privacy and package-validation tools
- Compatibility with agents that read `AGENTS.md` and Claude Code through `CLAUDE.md`

## The important privacy rule

Your real credentials belong in `.env`, which is ignored and must stay local. This download contains only `.env.example` with blank placeholders. Before sharing anything, run:

```bash
python3 scripts/privacy_scan.py .
```

See [PRIVACY.md](PRIVACY.md) for the full sharing checklist.
