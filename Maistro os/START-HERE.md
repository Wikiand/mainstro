# Start Here

You can use this workspace without coding. The agent handles the structure; you provide the goal and approve consequential actions.

## 1. Put the folder somewhere private

Move the unzipped `Maistro os` folder to a location you control. Do not use a public or shared folder for private business context.

## 2. Open it with your agent

Open the folder in an agent that supports workspace instructions. The two entry files are:

- `AGENTS.md` for Codex and compatible agents
- `CLAUDE.md` for Claude Code

Tell Codex: `Use $setup to configure this workspace with me.`

If your Codex surface does not insert skill names with `$`, say: `Use the setup skill to configure this workspace with me.`

## 3. Fill only the minimum context

The setup flow uses the templates in `system/context/`. Start with:

- `profile.md` — role, responsibilities, working preferences
- `business.md` — what the organization does and for whom
- `strategy.md` — the next 30–90 days
- `current-state.md` — metrics, open loops, and blockers
- `permissions.md` — what the agent may do without asking

Avoid passwords, recovery codes, private keys, government identifiers, raw contact exports, or unnecessary personal details.

## 4. Prime the session

Say `Use $prime.` Codex should summarize the current context, separate facts from assumptions, and confirm the most important priorities.

## 5. Use one practical workflow

Good first requests:

- `Use $today and help me choose the one thing to finish.`
- `Use $lockin on this brain dump.`
- `Use $task-audit on my weekly admin work.`
- `Use $implementation-plan to plan client-onboarding automation.`
- `Use $safe-share on this folder before I send it.`

## Optional connections

External services are optional. If a workflow needs credentials:

1. Copy `.env.example` to `.env`.
2. Fill only the keys you actually use.
3. Keep `.env` local and never send it with the workspace.
4. Grant the narrowest permissions possible.

## Before sharing any output

Run:

```bash
python3 scripts/privacy_scan.py <path-to-share>
```

Then inspect the result yourself. A clean automated scan reduces risk; it does not replace judgment.
