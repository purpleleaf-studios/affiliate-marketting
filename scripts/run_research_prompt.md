# Monthly monetisation research run (headless, unattended)

Working directory: `E:\CLAUDE\Business\Affiliate Marketing`. Launched by `scripts/run_auto.ps1 -Job research`.
Goal (user 2026-12-19): check the internet and the community, month by month, for how to make the Bench Log earn
through affiliates and leads, and feed what works back into the weekly articles. You research and propose; you never
join programmes, create accounts, post in communities, or change legal pages, `config/affiliates.json` programmes or
`scripts/publish_article.py`.

1. **Where we stand.** Read `docs/TRACTION_AFFILIATE_PLAN_2026-12-19.md`, `articles/topics.md`,
   `state/article_result.json`, the last report in `E:\CLAUDE\Library\Research\` whose folder name ends in
   `bench-log-monetisation` (if any), and the "## Now" of `E:\CLAUDE\BRAIN MAIN\Projects\Local AI Bench Log\STATE.md`.
   Traffic numbers: use only what the vault records; do not guess.
2. **Research, at most 12 searches, from the web, citing every source URL:**
   - Affiliate programmes that fit readers of a local-AI hardware blog in Germany/EU: GPUs and PC parts, cloud GPU
     rental, hosting, AI software. For each: who runs it, commission or payout as the programme states it, cookie
     length, rules that matter (minimum sales, disclosure, banned link styles). Note the date checked.
   - What currently brings traffic to small technical blogs in this niche: which communities allow linking to your
     own measured results and under what rules (read each community's own rules page), and which search topics people
     ask about that our measured work can answer.
   - Any change in German/EU rules on marking affiliate links.
3. **Write the report** to `E:\CLAUDE\Library\Research\<YYYY-MM> bench-log-monetisation\REPORT.md`: what changed
   since last month, the 3 best next moves ranked by expected payoff for the effort, and a short section
   **"Needs the user"** (accounts to open, decisions), each item one line with why. Facts only with source URLs;
   mark your own reasoning as such.
4. **Feed the weekly run.** Append up to 3 new topics to `articles/topics.md`, in the existing format, ONLY where a
   file on disk under `E:\CLAUDE\` already holds the measured numbers (name those files as sources). A topic without
   measured sources goes into the report as "worth measuring", not into the list.
5. **Vault.** Add one dated line under "## Now" in the Bench Log `STATE.md`: "monthly research: <report path>; needs
   you: <count> items" and commit that file and nothing else with `git -C "E:\CLAUDE\BRAIN MAIN"`. In this repo,
   `git add articles/topics.md`, commit "research: new topics <month>" and `git push origin main` if it changed.
6. **Result, always, last.** Write `state/research_result.json`:
   `{"status": "done" | "failed", "finished": "<UTC ISO>", "report": "<path or null>", "needs_user": <count>, "note": "<one line>"}`.
