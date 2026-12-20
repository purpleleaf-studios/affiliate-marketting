# Bench Log Reddit queue

Hermes posts from this file (skill `benchlog-reddit`, runner `E:\CLAUDE\Infra\Hermes\benchlog-reddit\run.ps1`).
Edit only through `E:\CLAUDE\Infra\Hermes\benchlog-reddit\queue.py`.

- `DRAFT`: written by Claude, waiting for the user's yes. Hermes never touches it.
- `APPROVED <date>`: the user said yes to this exact post file in a Claude chat on that date. Only Claude sets this.
- Hermes posts an `APPROVED` row on or after its "Not before" date, at most 1 post every 3 days, then marks it
  `DONE <url>`, `SKIP <reason>` or `CHECK <what it saw>`.
- Account: u/Sufficient_Wedding79 in BrowserOS neo. No URLs to our own sites in posts until the account has about
  100 karma (`Creative\Media\Purpleleaf Production\social\reddit\KARMA_DRAFTS_2026-12-19.md`).

| ID | Subreddit | Not before | Status | Post file |
|---|---|---|---|---|
| B1 | r/LocalLLaMA | 2026-12-22 | APPROVED 2026-12-19 | posts/B1.md |
| B2 | r/LocalLLM | 2026-12-29 | APPROVED 2026-12-19 | posts/B2.md |

## Run log

| Date | Who | What happened |
|---|---|---|
| 2026-12-19 | Hermes | nothing due, no live posts; signed in as Sufficient_Wedding79, karma 1 post / 7 comment recorded |
