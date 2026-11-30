# Demo video: knowledge, scripts and build files

These record how the explainer videos of 22 November 2026 were made. The video files themselves are not in this public
repository (the owner keeps them in a private companion repository).

| File | What it is |
|---|---|
| `KNOWLEDGE_FOR_CLAUDE_DESKTOP.md` | Facts-only knowledge base used to write the narration |
| `AE_Early_Warning_Narration_Script.md` | Final narration of the 13-minute narrated video |
| `AE_Early_Warning_Narrated.srt` | Its subtitles |
| `narration_prompt_and_script.md` | Earlier prompt and draft narration (superseded) |
| `build_slides.py`, `make_video.py` | Build the 80-second silent video (Pillow and ffmpeg). The paths inside point to the original machine: edit them first. |
| `screenshots/` | Dashboard screenshots used in the videos (taken from the demo) |

**Out of date in these files and in the videos** (they are kept as they were):
- The narrated video's last slide shows "Final report (4,000 words)". The final report is about **10,000** words.
- They say the university's AI-writing rules had not been checked. Since then it was found that GCU labels each assessment
  G, N or S; this module's label is still not known (see `../PROJECT_STATUS.md`).
- They say the ethics application was not submitted. See `../PROJECT_STATUS.md` for the current position.
- The video is a slide overview, not a live demonstration of the tool. For a demo, see `../DEMO_SCRIPT.md`.
