---
title: "The actual parts list: every component in the AI server, all of it second-hand, and why each one is there"
date: 2026-08-30
project: Local AI infrastructure / third node
status: ordered — nothing delivered, nothing assembled
part: companion to parts 1 and 2
stack: Ubuntu Server, Ollama, Open WebUI, SSH tunnels (mirroring the existing pc2 setup)
hardware: Supermicro X10DRi-T4+, 2x Xeon E5-2620 v3, 112 GB DDR4 ECC RDIMM, 1500 W Titanium, open 6-GPU frame, 8 TB Exos
---

**ORDERED** · nothing delivered, nothing assembled, nothing switched on · no benchmarks, no wattage, no thermals

Two entries ago this was a plan. One entry ago the money left the account. The question I keep getting back is the same one in the same words — *what did you actually buy* — so here is the whole list, item by item, with the reason each one is in the build rather than the obvious alternative.

One thing worth saying at the top, because it is the single fact that explains every other choice here: **every part I bought is used.** Not refurbished-with-a-warranty used. Liquidated-datacentre used, the stuff that comes out of a 2014 rack when the lease ends and nobody wants it any more. That is not a compromise I made reluctantly to hit a budget. It is the entire thesis of the build. Enterprise hardware is engineered for a duty cycle no consumer part is ever asked to survive, and the second-hand market prices it by fashion rather than by capability.

The GPUs are the exception, and they are the exception in the other direction: I did not buy them at all.

---

## The platform

**Supermicro X10DRi-T4+ — dual-socket LGA2011-3 motherboard**

This is the part the whole build is organised around, and I picked it for two features that have nothing to do with AI.

The first is **quad 10GBase-T onboard** — four Intel X540 ports soldered to the board. A 10 gigabit NIC is a real purchase on its own; getting four of them included removes an entire line item. One caveat I only found in the manual: the X540 does **1G or 10G and nothing in between**. No 2.5G, no 5G. If the fast link to my desktop is going to happen, my desktop needs a real 10GbE card, because there is no cheap middle rung to step onto.

The second is **IPMI 2.0 with KVM-over-IP**. The rig gets BIOS access, remote power control and remote OS install over the network, which means it never needs a monitor, a keyboard, or me standing in front of it. On a machine that lives in another room and is supposed to stay up, that is worth more than any number on the box. It is also the thing I am setting up *during* assembly rather than after — the moment you actually need out-of-band management is the moment the machine won't boot, which is exactly when you can't configure it.

Three constraints came with it that shaped everything downstream: 24 DIMM slots but **registered memory only**, ten SATA3 ports but **no M.2 slot** (2014 predates that being standard), and only **two x16 slots** among its six physical PCIe slots.

**2× Intel Xeon E5-2620 v3**

Six cores each, twelve threads each, and every one of those cores is slow by any modern standard. This is the weakest link in the build and I chose it knowingly. For anything that lives in VRAM the CPU barely matters — it shuffles data and gets out of the way. The risk is the specific class of model I most want to run: a mixture-of-experts coder that spills layers onto the CPU when it doesn't fit. There, a pile of slow cores is exactly the wrong shape of CPU, and I have no measurement, only a worry.

What makes the choice defensible anyway is the upgrade path. E5-2680 v4 and 2690 v4 are fourteen-core chips that drop into this same socket for roughly the price of a takeaway, provided the BIOS is at 2.0 or later. If the Xeons turn out to strangle the thing, that is a twenty-euro problem rather than a rebuild. So the cheap CPUs aren't really a decision about performance. They're a decision to defer the decision until I have data.

**112 GB of DDR4 ECC RDIMM**

A mix of matched DDR4-2400 modules and slower PC4-2133 ones, which sounds untidy and isn't, because **all of them run at 1866 MT/s regardless** — that's the E5-2620 v3's memory ceiling, so the faster sticks simply clock down and the mismatch stops existing.

The number is an awkward one and I'd rather name it than round it off: **112 GB is exactly 16 GB short of 128.** One DIMM short of the tidy, symmetrical population this board wants. That's not a capacity problem — this workload keeps its weights in VRAM and barely touches system memory — but it does mean my stick count doesn't land on either of Supermicro's validated layouts, and on a first boot with decade-old hardware, being off the validated map is the thing that costs you an evening. The plan for assembly is therefore to populate the layout the manual actually endorses and leave the odd stick out, rather than cram everything in and debug a no-POST at midnight. It goes back in once the machine is known-good.

For the record, the layout the manual endorses for six DIMMs on a dual-CPU board is **four on CPU1, two on CPU2** — not the three-and-three split intuition suggests. Four-plus-two gives CPU1 full quad-channel and keeps the matched sticks together on one socket. Three-plus-three would very likely POST too, but it isn't in the validated table.

### The one thing in this build I'm going to test rather than believe

The manual is unambiguous: **registered or load-reduced ECC only. Plain UDIMM will not POST on this board.** Twenty-four DIMM slots are only electrically possible *because* the memory is registered, and that's a real argument, not a marketing one.

Against that there's a persistent counter-claim, and it also comes from somewhere real: the Chinese X99 boards — Huananzhi, Machinist and friends — run these exact same Xeons on ordinary non-ECC desktop DDR4, and thousands of people are doing it right now. The standard explanation is that this is board-dependent, that those boards implement something Supermicro's don't, and that the "RDIMM is a myth" crowd are generalising from hardware that isn't this hardware. I think that explanation is correct.

**I'm going to try normal DIMMs in it anyway.** I have desktop DDR4 sitting in a drawer, the board will be open on a bench with nothing depending on it, and the entire cost of finding out is one boot attempt and a cleared CMOS. My prediction is that it doesn't POST and the manual wins. But this log is built on the rule that I don't print an opinion as though it were a measurement, and "everyone says it won't work" is an opinion no matter how many people are saying it. If it *does* boot, that's a genuinely useful data point for everyone buying one of these boards second-hand, because it changes the cheapest path to filling twenty-four slots. If it doesn't, I've lost ten minutes and I get to stop wondering.

There's a pleasing inversion in the pricing that makes this mostly academic for me either way: ECC server RAM is *cheaper* per gigabyte than the consumer DDR4 in a gaming PC, precisely because almost nothing outside a server can use it. The interesting part isn't saving money. It's that a decade of forum consensus on this question appears to be entirely untested, and I'm ten minutes away from testing it.

**2× SNK-P0048P heatsinks + 2× Arctic P9 92 mm fans**

The heatsinks came with the platform and they are **passive** — no fans, just fins. That's correct for the 1U and 2U chassis they were designed for, where a wall of screaming fans forces air through the fin channels. I am not building in a 1U chassis. I'm building on an open frame, which has no directed airflow at all, and a passive heatsink in still air is a decorative aluminium brick.

So the two Arctic P9s get **zip-tied directly onto the heatsinks**, aligned to blow along the fin channels rather than merely pointed in their general direction. My own build notes say this is the single most likely way this build fails, and it gets a load test before I call the machine done. It's also the least glamorous item in the entire project, which is exactly why I expect it to be the one that bites.

**1500 W Titanium PSU**

The arithmetic: roughly 820 W of GPUs, 170 W of CPUs and about 110 W of everything else — call it **1,100 W nominal**, with transients pushing toward 1,300. Fifteen hundred watts of Titanium-grade supply covers that with headroom rather than exactly. On a machine meant to run around the clock, buying a PSU that sits near its limit is how you buy it twice.

The requirement that actually constrained the choice was connector count: this build needs about **seven native PCIe 8-pin cables**, one per connector, with **no daisy-chained pigtails** — particularly not into the 5070 Ti's 12V-2x6 adapter. And a rule worth putting in writing because it kills hardware every year: **never use a MOLEX or SATA to PCIe power adapter for a GPU.** Not on this build, not on any build.

**Open 6-GPU frame**

Three cards, two of them large, plus fans zip-tied to heatsinks, plus a riser cable, do not go into a normal case. An open frame solves airflow and clearance in one move and is trivially expandable, at the cost of collecting dust and looking like a mining rig. The machine lives in another room and nobody has to look at it, so that's an easy trade.

Frame-specific rules from its own manual that apply to me: no more than five fans per motherboard header at one amp — handled by a SATA-powered ten-way PWM hub — and the riser support has to be aligned with a GPU *and* riser actually attached before it gets fixed in place. Three hundred millimetres is short for this frame.

**8 TB Seagate Exos · 256 GB SATA SSD · 2 TB NVMe with a PCIe adapter · a third PCIe riser**

The unglamorous supporting cast, and the half of any build that never makes it into the parts list people post.

The **SATA SSD boots the machine**, because a 2014 board can't easily boot from NVMe and fighting that isn't a good use of a weekend when the board has ten SATA ports sitting idle. The **NVMe holds the models**, and it needs a PCIe adapter card because there's no M.2 slot to plug it into. That one isn't a nicety: loading a 40 GB model off a spinning disk takes around three and a half minutes, every single time, and a machine you have to wait three minutes for is a machine you stop reaching for casually. The **Exos** is bulk storage. The **third riser** exists purely because the board has two x16 slots and I'm installing three cards.

---

## The GPUs, which I did not buy

**RTX 3090 (24 GB) + RTX 5070 Ti (16 GB) + RTX 3060 (12 GB) = 52 GB pooled.**

Not one euro of this build went to graphics cards. All three are already mine, and consolidating them into a single chassis is a decision I went back and forth on for a week.

Parts 1 and 2 described a 40 GB machine with the 3060 as a maybe. It's no longer a maybe — **all three cards go in the rig**, and my desktop keeps a GTX 950 purely to drive a monitor. What settled it was admitting I'd stopped gaming. Once that was true there was no argument left for keeping a fast card in the desktop, and 52 GB in one box makes an entire category of problem disappear: no distributed inference, no VRAM pooled across a network, no seam between machines.

I did look seriously at the alternative, and I want to record that it works, because the internet mostly insists it doesn't. Pipeline-parallel inference over LAN via llama.cpp's RPC server is real — only about sixteen kilobytes of activations cross the wire per token, so decode is barely affected and prefill absorbs the cost — and the board's quad 10GbE would have carried it comfortably. It stays in my notes as a fallback. Two things to know before anyone tries it: **Ollama has no distributed inference at all**, so you'd be dropping down to llama.cpp directly, and llama.cpp's RPC server has **no authentication whatsoever**. LAN only. Never exposed.

The real cost of the GPU decision isn't on any invoice. The 3090 is in my desktop right now doing real work, and it comes out so that a machine in the other room becomes worth having. **Fifty-two gigabytes of pooled VRAM is the headline. A weaker main PC is the invoice.**

---

## What I deliberately did not buy

The RAM that would close the 16 GB gap and give both CPUs full quad-channel. It's a twenty-five euro upgrade — ECC RDIMM is that cheap — and I skipped it on purpose, because GPU inference keeps the weights in VRAM and CPU memory bandwidth is close to irrelevant to this workload. Buying it before assembly would have been buying a round number rather than a capability. If the machine ever tells me it wants more system memory, I'll believe the machine. I won't buy it to make 128 look nicer than 112.

Nothing for the laptops either. A MacBook Air M3 has roughly a tenth of the 3090's memory bandwidth, and in pipeline parallelism the slowest node gates every single token — adding it to a cluster that already fits the model makes the cluster *slower*. It gets to be a client. It doesn't get to be a node.

---

## What is not in this post

Any number I haven't measured. No tokens per second, no wall wattage, no thermals, no verdict on whether two slow Xeons choke an MoE model that spills off the cards. I have opinions about all four, and they stay opinions until there's a meter on the socket.

I also can't give a clean total for what this cost, because it was bought in pieces over several weeks from several sellers, and a figure reassembled from memory is exactly the kind of number this log exists to not print.

Next entry: what actually turned up in the boxes, whether it POSTs — and whether a Supermicro dual-socket board really does refuse plain desktop DDR4, or whether ten years of people repeating that turns out to be one of those things nobody ever actually plugged in.
