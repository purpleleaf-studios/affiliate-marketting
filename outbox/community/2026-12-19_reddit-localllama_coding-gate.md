# r/LocalLLaMA — coding gate post (draft, 2026-12-19)

Status: DRAFT, not posted. You post it by hand from your own account.
Source of every number: `src/pages/log/which-local-llm-can-actually-write-code.astro` (published 19 Dec 2026).

## Before posting

- r/LocalLLaMA's wiki asks for at least 5 subreddit karma to post and 10 Reddit karma to comment
  (mirror of the wiki: https://r.datuan.dev/r/LocalLLaMA/wiki/index, read 2026-12-19). If the account is
  new there, comment helpfully in a few threads first.
- Same wiki: disclose affiliation, keep self-promotion to roughly 1 in 10 of your contributions.
- Flair: "Discussion" (or "Resources" if that flair exists when you post).
- Post type: **text post**. Repo link first, blog link last. Don't post a bare link.
- Best time: weekday, morning US Eastern (afternoon in Germany).
- Stay for the first 1–2 hours and answer questions. That matters more than the text.

## Title (pick one)

1. I hid the tests from 5 local models and made them write code through an agent harness. Qwen 4 35B-A3B passed in 64 s; one model wrote correct code and still failed
2. Hidden-test coding gate for local models: Qwen 4 35B-A3B 33/33 in 64 s on 2x RTX 3060, Qwen 3.8 27B right but 45 min
3. Can a local model do a small coding job unsupervised? Hidden tests, 5 models, results + repo

## Body

I wanted to know if I can hand a local model a small, fully specified coding job and walk away, without reading its answer myself. "All tests pass" from the model's own report isn't good enough (I've seen a local model say that when it wasn't true), so I built the test the other way round.

**Setup**

- The model runs inside Claude Code pointed at a local endpoint (llama.cpp / Ollama), no plugins or personal settings.
- Task: one Python file, three functions (two to write, one bug to fix). Rules in the docstrings.
- It sees 3 tests. It never sees the 33 that grade it; those are copied in after it finishes. I also check it didn't edit the visible tests.
- My reference solution passes all 33 before any model runs. Time limit 50 min.

**Results**

| Model | Hidden tests | Time | Verdict |
|---|---|---|---|
| Qwen 4 35B-A3B, IQ4_XS | 33/33 | 64 s | Pass, stopped on its own |
| Nemotron 3.5 Lightning 30B-A3B, Q4_K_M | 33/33 | 9 min | Pass, but never said it was done |
| Qwen 3.8 27B, Q4_K_M | 33/33 | 50 min limit | Fail: right code, ~45 min to get there |
| Qwen 3.8 27B, Q8 | 32/33 | 31 min | Fail: one trailing hyphen |
| Agents-A1 35B, Q4_K_M | 0/33 | 50 min limit | Fail: 5 tool calls in 50 min |

Hardware is not equal, so this isn't a fair race between models, it's what runs on what I own: Qwen 4 on 2x RTX 3060 12 GB with llama.cpp; Qwen 3.8 Q4, Nemotron and Agents-A1 on one 16 GB card with Ollama, partly on CPU (43% for Qwen 3.8, 49% for Nemotron); the Q8 run on a 3090 + 3060.

**Things I didn't expect**

- Qwen 3.8 27B Q4 got fully correct code, but at ~45 min, then kept going into the limit. Correct and unusable.
- The Q8 run failed one test: slug max 60 chars and must not end in a hyphen. It cut at 60 and left the hyphen.
- Nemotron passed all 33 but stripped every space before parsing durations, so it accepts "1 h" and "1 0h", which the spec forbids. My hidden tests had a gap and it walked through it. It also hit the 40-turn cap instead of stopping.
- Qwen 4 rejected both bad inputs and stopped after 11 turns.

**Harder test:** a small Godot 4.6 project in GDScript, 3 files to change, integer money in cents, basis-point rounding, a ledger that must stay consistent. 5 visible / 32 hidden tests. To check the hidden tests catch real mistakes I wrote 9 plausible wrong solutions (float rounding, wrong tie order, etc.); each fails at least one. Qwen 4: 32/32 hidden, 5/5 visible, 367 s, 29 turns, stopped on its own, and its completion report matched the facts.

**Two settings that decided runs**

- Qwen 4's chat template returns HTTP 400 on the harness's default effort level. First run died in 1 s. `--effort high` fixed it.
- One model stalled because the tool allow-list only permitted pytest and it wanted to run its own quick script. Test 1 now allows python.

**Limits:** one run per model, two small fully specified jobs. Says nothing about design work, big codebases or vague tasks. The tests are public now, so future models may have seen them; if you use this as a gate, write your own hidden tests.

Repo with the tests, every model's code and the runner scripts: https://github.com/purpleleaf-studios/local-llm-coding-gate

Full write-up (my blog, no ads): https://benchlog.eu/log/which-local-llm-can-actually-write-code

Happy to run other models through it if people suggest ones that fit in 12–24 GB.

## Notes for replies

- If asked "why not a standard benchmark": this is a pass/fail gate for one question (can I trust it unsupervised on my hardware), not a ranking.
- If asked about the agent harness: Claude Code with `--bare`, pointed at the local server. Don't claim details that aren't in the repo; check the repo's README before answering.
- Don't mention Klarverk in the post or replies unless someone asks who you are.
