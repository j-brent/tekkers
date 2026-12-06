# Markdown patterns

Copy-ready snippets for common shapes, plus notes on how each surface renders Markdown.

## Headline then support (most messages)

```markdown
Password-reset logins work again. The token cache wasn't cleared on reset; it is now.

Verified with the auth test suite (42 passed) and a manual reset in Chrome. Not checked in Safari.
```

No heading. Two short paragraphs. The first line is the outcome.

## Decision table

```markdown
I recommend **Option B**: it costs a bit more now but removes the nightly batch job. I need your choice by Tue 8 Dec, 5 p.m. CET.

| Option | Upfront effort | Monthly cost | Main risk |
|---|---|---|---|
| A. Patch the batch job | 1 day | $400 | Breaks again at 2× volume |
| B. Switch to events (recommended) | 4 days | $520 | New queue to operate |
| C. Do nothing | none | $400 | Reports stay 6 h late |
```

## Status at a glance

```markdown
Two of three services are migrated; billing is blocked on a DBA review (requested Mon, owner: Priya).

| Service | Status | Note |
|---|---|---|
| Orders | ✅ Done | Live since 2 Dec |
| Catalog | ✅ Done | |
| Billing | ⏸ Blocked | Needs DBA sign-off |
```

## Steps

```markdown
To rotate the API key (about 5 minutes):

1. Open **Settings → API keys** and select **Create key**.
2. Copy the new key into `API_KEY` in your `.env` file.
3. Restart the service: `npm run restart`.
4. Delete the old key. **This breaks any client still using it.**

It worked if `npm run health` prints `ok`.
```

## Collapsed detail

```markdown
<details>
<summary>Full test output (212 tests, all passed)</summary>

…paste here…

</details>
```

Leave a blank line after `<summary>` so Markdown inside renders.

## One alert, only when it matters

```markdown
> [!WARNING]
> The migration rewrites the `orders` table and can't be rolled back. Take a backup first.
```

Alert types on GitHub: `NOTE`, `TIP`, `IMPORTANT`, `WARNING`, `CAUTION`. Use at most one or two per message.

## Task list for asks

```markdown
What I need from you:
- [ ] Approve the schema change (PR #212) by Thu
- [ ] Confirm the launch date with marketing
```

## Surfaces

| Surface | Renders | Adjust |
|---|---|---|
| GitHub (PRs, issues, READMEs) | Full GFM: tables, task lists, alerts, `<details>`, Mermaid | Everything above works. |
| Claude / chat apps / IDE chat | Most GFM; Mermaid varies | Prefer tables and lists; keep diagrams small; give a sentence version of any diagram. |
| Terminal (CLI agents) | Often raw or partial Markdown | Short lines, few tables, no Mermaid; lists and blank lines carry the structure. |
| Slack | Its own *mrkdwn*: `*bold*`, `_italic_`, no tables or headings | Lists and short paragraphs; put tables in a code block or a linked doc. |
| Email | Usually rendered from HTML or plain text | Subject line carries urgency and ask (`[Decision needed by Fri] …`); body headline first. |

When unsure of the surface, write so the message still reads well as plain text: a headline sentence, short paragraphs, simple lists.
