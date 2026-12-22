Title: Lip-sync was 86% of my AI video render, so the RTX 3090 vs 5070 Ti question barely mattered

I timed one scene of an animated short across the cards I own: an RTX 3090, an RTX 5070 Ti and two 12 GB 3060s. Keyframes took about 10 minutes, the action shots about 27, and lip-sync plus refine took about 3 hours 45. That is 86% of the whole render on one stage.

Per unit of work the 3090 and the 5070 Ti came out level: one action shot was 132 s on the 3090 and 115 to 225 s on the 5070 Ti, and a lip-sync window was about 6.5 min on each. So the 24 GB card finished its part after roughly 37 minutes and then sat idle for three hours while the 16 GB card worked alone.

The 3060s could not join in at all. The video models are 14B class and do not fit in 12 GB without offload. They do audio, interpolation and overnight LoRA training instead.

Full numbers, including the parts I did not test and the one figure I still need to measure properly:
https://benchlog.eu/log/rtx-3090-vs-5070-ti-vs-3060-comfyui-video
