# Article topics (the weekly run takes the first open one)

Each topic names the files that hold its measured numbers. The weekly run reads ALL of them before writing and may
use no number that is not in them. The monthly research run adds topics here, always with sources on disk.
Mark a topic `[x]` when its article is published, `[skip: reason]` when it cannot be written honestly.

- [x] https://hoppingproject.netlify.app/log/which-local-llm-can-actually-write-code (published 2026-12-19 by Claude, reviewed)
  **Which local LLM can actually write code? Five models, hidden tests, one clear winner.**
  Search intent: "best local llm for coding", "qwen 4 coding test", "local llm claude code".
  Sources: E:\CLAUDE\Infra\Local Models\coding-acceptance-test\README.md | E:\CLAUDE\Infra\Local Models\coding-acceptance-test\results.json | E:\CLAUDE\Infra\Local Models\coding-acceptance-test-2\README.md | E:\CLAUDE\Infra\Local Models\coding-acceptance-test-2\results.json
  Link: https://github.com/purpleleaf-studios/local-llm-coding-gate . Products: rtx-3060-12gb (Qwen 4 ran on two of them).

- [x] https://benchlog.eu/log/rtx-3090-vs-5070-ti-vs-3060-comfyui-video (published 2026-12-22, unattended run)
  **RTX 3090 vs RTX 5070 Ti vs RTX 3060 for ComfyUI video: measured times from a real production.**
  Search intent: "3090 vs 5070 ti comfyui", "rtx 3060 wan 2.2", "best gpu for ai video 2026".
  Sources: E:\CLAUDE\Infra\AI Server\docs\GPU-FLEET-PLAYBOOK_2026-11-18.md
  Only numbers marked [measured] in the source count as measured; say "community reports" for the 3060 video figure.
  Products: rtx-3090, rtx-5070-ti, rtx-3060-12gb.

- [ ] **Nemotron 3.5 Lightning vs Qwen 3.8 27B on a 16 GB card: speed, recall, logic, German.**
  Search intent: "nemotron vs qwen", "best local llm 16gb vram", "local llm german".
  Sources: E:\CLAUDE\Infra\Local Models\nemotron-vs-qwen-2026-10-04\README.md | E:\CLAUDE\Infra\Local Models\nemotron-vs-qwen-2026-10-04\bench-nemotron-3.5-lightning.json | E:\CLAUDE\Infra\Local Models\nemotron-vs-qwen-2026-10-04\bench-qwen3.8_27b.json
  Products: rtx-5070-ti.

- [ ] **One job per card: how to run a mixed-GPU home AI server without wasting any of it.**
  Search intent: "multi gpu comfyui different cards", "mix 3090 and 3060".
  Sources: E:\CLAUDE\Infra\AI Server\docs\GPU-FLEET-PLAYBOOK_2026-11-18.md
  The playbook is partly a design: describe only what it marks [measured] as tested. Products: rtx-3090, rtx-3060-12gb.
