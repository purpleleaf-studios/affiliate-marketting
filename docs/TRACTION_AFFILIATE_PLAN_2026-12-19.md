# Bench Log: affiliate + traction plan (2026-12-19)

Written by Claude after an audit of the site, the posts and the vault notes. User asked: "make it effective for
affiliate marketing and traction". Automation stays on (user 2026-12-19: "Keep it running").

## What the audit found

1. **There is not one affiliate link on the site**, and no affiliate programme has been joined. The site cannot
   earn from affiliates as it stands.
2. **No call to action for the #1 business goal** (installation/consulting leads for Klarverk, per
   `PROJECT_BRIEF.md`). The only path is "email me to be told". No post ends with an offer.
3. **The topic has drifted.** The three drafts waiting in the queue (2026-12-08, -14, -17) are about Purpleleaf film
   directing (Bumble's legs, method runs, Apollo lighting). They are good stories, but there is nothing to buy in them
   and they do not serve the niche the brief sets: local AI on real hardware for European creators and small firms.
4. **No traffic: 4 visits in 7 days** (2026-11-29). The cause is distribution, not SEO: a new domain with no
   inbound links gets almost no crawl (FACTS.md, the Fachfinder lesson).
5. **Domain and duplicates:** the site runs on `hoppingproject.netlify.app` (looks temporary, weak trust), and the
   same repo also deploys to two other Netlify sites, which serve duplicate copies of every page.

## The plan

### A. Content that can earn (Claude, after the user OKs the direction)
- **Every post has to contain one measured finding on hardware or software a reader can buy or rent.** The
  drafting prompt (`scripts/run_pipeline_prompt.md`) gets this as a hard filter. Film-directing stories go to
  Purpleleaf's own marketing channel instead.
- **Evergreen pages written for search**, each built from numbers we already measured:
  - "RTX 3060 vs 3090 vs 5070 Ti for ComfyUI video": real stage times from production
    (lip-sync ~6.5 min per window on 3090 and 5070 Ti; 14B video models 5-10x slower on 12 GB cards).
  - "A 96 GB AI server from used parts": parts list, prices paid, what worked (the two server-build posts already
    have it).
  - "Which local LLM can actually code?": from the public `local-llm-coding-gate` repo.
  - "Local AI under DSGVO for a small firm": the LocalKI deployment, ending in the Klarverk offer.
- **A "Tested hardware" page:** each part we really run, with the measured number beside it and an affiliate
  link. Nothing we haven't run goes on it (brief: no invented figures).

### B. Affiliate setup (user: accounts are yours to create)
- **Hardware:** Amazon.de PartnerNet (GPUs, RAM, PSUs, drives). Check the current terms when signing up; new
  accounts must make their first sales within a set period or they are closed.
- **Cloud GPU / hosting:** referral programmes from GPU-rental and hosting providers suit readers without a big
  card ("no 24 GB card? rent one for this workflow"). Check each programme's terms and fit before joining.
- **Law (Germany):** affiliate links must be marked as advertising ("Werbung" / "Anzeige" or an equivalent clear
  label), and the Datenschutz must name each programme in the same commit that adds its links.

### C. Lead capture for Klarverk (Claude)
- A short box at the end of every post: "Want this running in your company, on your own hardware, DSGVO-compliant?
  Klarverk sets it up." Links to klarverk.de. No new tracking.

### D. Domain and clean-up (user decides; Claude does the work)
- Buy `benchlog.eu` (€5.88/yr at Porkbun as of 2026-08-26) and point the site at it, with the netlify subdomain
  redirecting to it.
- Delete the two duplicate Netlify sites (`magical-nasturtium-…`, `boisterous-rabanadas-…`) in the Netlify
  dashboard.

### E. Distribution: where traction actually comes from (user posts; Claude drafts on request)
- One measured finding per post, shared where the audience already is: r/LocalLLaMA, r/comfyui, the Ollama and
  llama.cpp communities, Hacker News for the strongest one. Lead with the number, link to the post or repo.
- First up: the coding gate (repo is public), then the GPU comparison.
- Every external link is also what makes Google crawl the site (point 4).

## Measure (Cloudflare analytics + Search Console)
- Monthly: visits, referrers, clicks on affiliate links, Klarverk enquiries.
- Re-check after 60 days (2027-02-19). If distribution posts bring visitors but nobody clicks, change the offer,
  not the volume.

## Who does what
| Step | Who |
|---|---|
| Content filter in the drafting prompt, evergreen pages, Klarverk box, "Werbung" labels, Datenschutz | Claude |
| Join affiliate programmes, buy domain, delete duplicate Netlify sites, post to communities | User |
