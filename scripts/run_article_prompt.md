# Weekly article run (headless, unattended)

Working directory: `E:\CLAUDE\Business\Affiliate Marketing` (the Bench Log repo). Launched by
`scripts/run_auto.ps1 -Job article`. The user set this up to run without them (2026-12-19: "i dont want to attend it
but i want it to run regularly"). **The publisher script, not you, decides whether an article goes live**: it checks
privacy, style, numbers against sources, links and the build. Never bypass it, never edit it, never edit
`config/affiliates.json` programmes, `src/pages/impressum.astro` or `src/pages/datenschutz.astro`.

Do these steps in order. If a step fails, write the result (step 7) and stop.

1. **Kill switch.** If `state/ARTICLES_PAUSED` exists, write status `paused` (step 7) and stop.
2. **Refresh old pages.** Run `python scripts/publish_article.py rerender`. This adds affiliate links to published
   articles once the user has activated a programme. Note its output.
3. **Pick a topic.** Read `articles/topics.md` and take the first topic marked `[ ]`. If none is open, status
   `no-topic` (step 7). Read every source file it lists, completely.
4. **Write the article** to `articles/queue/<slug>.txt` in exactly this format (see the docstring of
   `scripts/publish_article.py`):
   ```
   slug: <3-13 lowercase words with hyphens, matching what people search for>
   title: <plain, specific, promises the measured answer>
   description: <110-180 characters, the search snippet, includes the main search phrase>
   summary: <2-3 sentences for the home page>
   stamp: tested · <topic> · <count>
   meta: <today as "19 Dec 2026"> · <hardware or models, short>
   sources: <every source file path you used, separated by " | ">
   ---
   <body: HTML fragment using only p, h2, h3, ul, ol, li, strong, em, code, a, table, thead, tbody, tr, th, td, blockquote>
   ```
   - **Shape for search and for readers:** answer the question in the first paragraph, with the key number. Then a
     table of the measured results. Then what it means for someone choosing hardware or a model, what went wrong, and
     what was not tested. 800-1400 words. Two to four `h2` headings that use the words people search for.
   - **Voice:** first person, plain, short paragraphs, honest about failures. Read
     `src/pages/log/nod-right-numbers-backwards-conclusion.astro` for the voice. No long dashes, no emojis, no hype.
   - **Truth:** every number must be in the source files, written the same way (the publisher checks). Mark
     inferences as inferences. Never invent a price, a speed, a feeling or a quote.
   - **Privacy:** no IPs, host names, ports, paths, emails, client names, people's names, money earned or owed.
     Say "my AI server", "my main PC", "a client project".
   - **Licences:** never recommend a model, LoRA or tool listed in
     `E:\CLAUDE\BRAIN MAIN\Resources\Generative Media\NO-COMMERCIAL-REVIEW.md`. If a source names one, leave it out.
   - **Affiliate links:** only for products in `config/affiliates.json` that the article really used, written as
     `{{aff:<key>|<link text>}}`, at most 3 per article, where a reader would naturally want to buy. Never a raw shop
     link. They render as plain text until the user activates the programme; that is fine.
   - Other links: https only, to the real source (the public GitHub repo, a model's official page).
5. **Gate.** Run `python scripts/publish_article.py check articles/queue/<slug>.txt`. If it lists errors, fix the
   article and check again, at most 3 times. Never "fix" a number check by changing a number to one that is not in a
   source; drop the sentence instead. Still failing: move the file to `articles/rejected/`, add a line under the
   topic in `topics.md` with the reasons, status `rejected` (step 7).
6. **Publish.** Run `python scripts/publish_article.py publish articles/queue/<slug>.txt`. It renders the page, adds
   the home-page entry, sitemap, RSS and preview card, builds the site, commits and pushes (Netlify deploys). On
   success mark the topic `[x] <url>` in `topics.md`, then `git add articles/topics.md`, commit
   "articles: mark <slug> published" and `git push origin main`.
   Then write a ready-to-paste community post to `outbox/community/<date>_<slug>.md`: a Reddit-style title that
   leads with the number, and 120-200 words in the same voice that stand on their own and end with the link. The user
   posts it by hand if they want; you never post anywhere.
7. **Result, always, last.** Write `state/article_result.json`:
   `{"status": "published" | "no-topic" | "rejected" | "paused" | "failed", "finished": "<UTC ISO>", "url": "<or null>", "title": "<or null>", "affiliate_links": [..], "rerender": "<step 2 output, one line>", "note": "<one line>"}`.
   In the vault, add one dated line under "## Now" in `E:\CLAUDE\BRAIN MAIN\Projects\Local AI Bench Log\STATE.md`
   ("auto article: <status>, <url or reason>") and commit only that file with
   `git -C "E:\CLAUDE\BRAIN MAIN" commit` (no push needed; never pull).
