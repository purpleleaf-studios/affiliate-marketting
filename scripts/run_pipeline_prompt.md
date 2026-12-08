# Posting-automation run (headless, every 3 days)

Working directory: `E:\CLAUDE\Business\Affiliate Marketing` (the Local AI Bench Log repo).
Launched by `scripts/run_posting.ps1`, which reads `state/last_result.json` when you finish and
alerts the user if it is missing or says `failed`. Do these steps in order. If a step fails, stop,
write the failure to `state/last_result.json` (step 11) and end; never skip ahead silently.

**The main output of every run is ONE Substack post plus a paste-ready prompt that the user gives
to ChatGPT's browser agent, which posts it from his signed-in browser.** Substack has no posting
API for us (`FACTS.md`), so you never post anything yourself.

1. **Cutoff.** Run
   `python -c "import sys; sys.path.insert(0,'scripts'); import pipeline_state as p; print(p.read_last_run() or '')"`
   If it prints nothing, use the date 7 days ago (YYYY-MM-DD) as `<cutoff>`; otherwise use the
   printed value.
2. **The vault is local; do NOT `git pull` it.** Its only remote is pc2, which is usually off, and
   a failed pull stopped every run before 2026-12-08. Read `E:\CLAUDE\BRAIN MAIN` as it is on disk.
3. `python scripts/scan_activity.py "E:\CLAUDE\BRAIN MAIN" <cutoff>` and read the JSON. Each entry
   has `project`, `commits` (real vault commits in the window), `now` (the project's current
   "## Now" text) and `state_md`.
4. **Empty list:** run `python scripts/scan_activity.py "E:\CLAUDE\BRAIN MAIN" --health`.
   Health fails (non-zero) -> status `failed`, reason "scanner blind: vault format moved". Health
   passes -> status `no-news`, skip to step 9. An empty result and a broken reader must never look
   the same.
5. **Pick ONE story** for the Substack post: the most interesting real thing from the window, a
   session, a test, a number, a decision, a failure and what it taught. Not routine noise (renames,
   housekeeping, reminders). Don't repeat a story already in `outbox/substack/` or `published/`.
   Read that project's full `STATE.md` (and the files it points at, if needed) before writing. If
   nothing in the window is worth a reader's time, status `no-news`.
6. **Write the post** to `outbox/substack/YYYY-MM-DD_<slug>.md` (today's date) in this exact shape:

   ```
   # <Title>

   *<Subtitle, one line>*

   <body, 500 to 1000 words>
   ```

   **Voice: it must sound like the user, not like AI.** Before writing, read these, which are his
   own voice:
   - `E:\CLAUDE\BRAIN MAIN\Projects\ADHD Data\Substack Drafts\mind-body-lag-7.4.26.md`
   - `E:\CLAUDE\BRAIN MAIN\Projects\ADHD Data\Substack Drafts\i-gave-my-memory-a-job-2026-12-07.md`
   - `E:\CLAUDE\Creative\Media\Purpleleaf Production\social\substack\01_why-we-remake-silent-films.md`
   First person, plain, conversational, short paragraphs, honest about what went wrong. **No long
   dashes (— or –), no `---` dividers, no emojis, no hype words** ("game-changer", "revolutionary",
   "dive in", "unlock", "in today's fast-paced world"). No placeholders of any kind: ChatGPT will
   paste the text as is.

   **Truth:** every number, model name, time, cost or result must be in the `STATE.md` / commit
   text you read. If you can't trace it, leave it out. Never invent a feeling, a quote or an event.

   **Privacy, hard rules (this is public):** no client names or client work details (NOVA, Proof
   Pack or any paid job), no names of other people, no IP addresses, hostnames, ports, file paths,
   usernames, emails, API keys, account names, money owed or earned, health details beyond what
   the user already published, nothing from pc2 and nothing NSFW or non-commercial. Say "my AI
   server", "a client project", "my main PC". If the story can't be told without these, pick
   another story.

   **Publication:** projects whose `STATE.md` frontmatter `cluster:` contains `purpleleaf`
   (films, audio, books, games) go to **Purpleleaf Production**
   (`https://purpleleafstudio.substack.com/publish/post?type=newsletter`). Everything else (AI
   builds, tools, the server, the working-with-ADHD journey) goes to the user's personal
   **bikkuk** (`https://bikkuk.substack.com/publish/post?type=newsletter`).

7. **Write the ChatGPT prompt** to `outbox/substack/YYYY-MM-DD_<slug>_CHATGPT_PROMPT.md`, and copy
   the same text to `outbox/substack/LATEST_CHATGPT_PROMPT.md` (overwrite). Exactly this, filled in:

   ```
   Publish one post on my Substack. I am already signed in to substack.com in this browser; if you are not signed in, stop and tell me, do not try to log in.

   Publication: "<Purpleleaf Production | bikkuk>". Start a new post here: <url from step 6>

   1. Open the link above.
   2. Title = the line starting with "# ". Subtitle = the italic line under it (without the asterisks).
   3. Body = everything after the subtitle, copied word for word. Do not rewrite, shorten, add emojis or add dashes. Turn "## " lines into Heading 2, **text** into bold, *text* into italic, "- " lines into a bullet list, and [text](url) into a link.
   4. Audience: Everyone. Send as email to subscribers: yes. Leave every other setting as it is.
   5. Before publishing, show me a screenshot of the finished post preview and wait for my "go". Then publish.
   6. When it is published, give me the URL.

   Do not change the About page, settings or any existing post.

   ===== POST =====

   <the full post from step 6, word for word>
   ```

8. **Blog copy (optional).** If `pending/` (top level only, not `pending/_stale/`) holds fewer
   than 2 `.md` files, also save the post as a Bench Log draft in `pending/YYYY_MM_DD_<slug>.md`
   with frontmatter (`title`, `date`, `project`, `status: draft`) matching the other files there.
   Otherwise skip; the blog queue cap is 2 (`BRAIN MAIN/System/Exposure-Protocol.md` §5). Never
   publish or push the site.
9. **ADHD profiler feed** (unchanged). For every `state_md` path from step 3, run
   `python "E:\CLAUDE\BRAIN MAIN\System\tools\self_extract.py" "<state_md path>"`, then
   `python "E:\CLAUDE\BRAIN MAIN\System\tools\regenerate_profile.py" "E:\CLAUDE\BRAIN MAIN\Projects\ADHD Data\observations.md" "E:\CLAUDE\BRAIN MAIN\Projects\ADHD Data\PROFILE.md"`.
   Never promote anything to `observations.md` yourself. A failure here is noted in the result
   note, not a run failure.
10. **Commit, never push.** In this repo: `git add outbox/ pending/` and commit "auto: substack
    draft <slug>" if anything changed. In the vault: `git -C "E:\CLAUDE\BRAIN MAIN" add
    "Projects/ADHD Data/observations.pending.md" "Projects/ADHD Data/PROFILE.md"
    "Projects/Local AI Bench Log/STATE.md"` and commit if anything changed, after updating that
    STATE.md's "## Now" with one dated line: which post is waiting to go out and to which
    publication (or "no news this window").
11. **Result file, always, last.** Write `state/last_result.json`:
    `{"status": "prompt-ready" | "no-news" | "failed", "finished": "<UTC ISO time>", "prompt_file": "<path or null>", "publication": "<name or null>", "title": "<title or null>", "note": "<one line>"}`
    Then, only if status is not `failed`, run
    `python -c "import sys,datetime; sys.path.insert(0,'scripts'); import pipeline_state as p; p.write_last_run(datetime.datetime.now(datetime.timezone.utc).isoformat())"`.
