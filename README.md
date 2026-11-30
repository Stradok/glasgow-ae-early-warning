# Weather, air quality and weekly A&E attendance in Glasgow

## Start here with Claude Code (new computer or new session)
Using another AI (ChatGPT or any assistant that cannot open this folder)? Give it the single file
[`PROJECT_BRIEF_FOR_AI.md`](PROJECT_BRIEF_FOR_AI.md): proposal, what changed, results, what is ready, what was handed over.

Open this folder, start `claude`, and paste this prompt:

```
You are taking over this project. Read before you change or run anything.

1. Read in this order:
   - CLAUDE.md                     the rules; follow them
   - docs/PROJECT_STATUS.md        what is done and what is open (the current position)
   - docs/PROJECT_LOG.md           what was done, when, and why
   - docs/NEW_PC.md                setting up on this computer
   - docs/HANDOVER.md              taking over, known gaps
   - docs/ARCHITECTURE.md          how it is built and why
   - analysis/RESULTS.md           results and every caveat
   - prototype/README.md           the tool's commands, rules and limits
   - report/final_report_PLAN.md   only when working on the final report

2. What is what:
   - analysis/                     data, models, evaluation, figures, tests; numbers come from analysis/results/
   - prototype/                    the early-warning tool (command line and local web page) and its tests
   - report/                       interim report; final/ is an empty skeleton of the final report;
                                   final_report_results_DRAFT.tex is an AI-assisted draft the student must rewrite
   - docs/                         guides, status, log, ethics evidence, DEMO_SCRIPT.md
   - docs/submissions/             what was handed over as the initial prototype (zip is on the GitHub release)
   - docs/video/                   video knowledge, narration and build files (some statements are out of date: see its README)
   - Private repository Stradok/glasgow-ae-private (owner only): ethics forms, university papers, videos, message drafts,
     global Claude instructions and old chat history. Ask the owner before cloning or reading it.

3. Older files record the past (interim report, progress_report.pdf, video files). If they disagree with
   docs/PROJECT_STATUS.md, trust PROJECT_STATUS.md, and tell me about the difference.

4. Rules that must hold: this repository is public, so add no private material. Do not commit, push, delete or overwrite
   without my approval. Do not create officer accounts or print passwords. Do not run `make reproduce` unless I ask.
   Do not draft report text for submission until I confirm the module's AI category (G, N or S) and what it allows.
   Never describe the tool as clinically validated or endorsed by Public Health Scotland or the NHS.

5. Then check `git status` and `git log --oneline -5`, compare today's date with the deadlines in PROJECT_STATUS.md,
   and give me a short summary: current state, what is open, what is overdue. Ask me what to do next.
   If I ask you to set up the project: `make setup`, then `make test`
   (expected: 18 passed, 112 / 112 numbers confirmed, 97 passed). Show the real output.
```

## About the project
Honours project MHW225671 (student: Muhammad Ahmer Khalid). **Status (30 Nov 2026):** analysis and prototype are finished and tested
(18 + 97 tests, 112 of 112 quoted numbers confirmed); the final report is still to be written. It asks whether weather and air-quality data improve one-week-ahead
forecasts of A&E attendance at Glasgow hospitals (QEUH, GRI, and RHC as a secondary site), and builds a prototype early-warning
tool in which a named officer approves every alert. Decision support only: not clinically validated, predictive not causal.

## What is here
| Folder | Contents |
|---|---|
| `analysis/` | Data pipeline, models (GAM, XGBoost), rolling-origin evaluation, robustness and forecast-weather experiments, figures, tables, 18 tests. **Start with `analysis/RESULTS.md`.** |
| `prototype/` | The early-warning tool: forecast, low/medium/high risk class, drivers, officer approval with a tamper-evident log; command line and a local web page with login and a guided tour. 97 tests. See `prototype/README.md`. |
| `report/` | Interim report (LaTeX, PDF, Word), a plan and a compilable skeleton for the final report (`final_report_PLAN.md`, `final/`), and a draft results chapter. |
| `docs/` | Guides and status: **start with `docs/HANDOVER.md`** (taking over) or `docs/GETTING_STARTED.md` (running it). Project log, new-computer guide, demo script, submitted prototype and video files: index in `docs/README.md`. |

## Headline results (146 test weeks, 7 Jan 2024 to 18 Oct 2026; details and caveats in `analysis/RESULTS.md`)
- A GAM with weather beats repeating last week's attendance: 22.5% lower error at QEUH, 16.0% at GRI (Holm-corrected p < 0.001).
- Weather adds value over the same model without it at QEUH (12.9%, p < 0.001); at GRI the result is inconclusive (7.1%, p = 0.054).
- Temperature carries the gain; air quality, humidity and rain add nothing. It is an association, not a causal effect.
- With real archived forecast weather QEUH keeps the gain; GRI keeps only part of it.
- Alerts catch only about a third to a half of high-pressure weeks (wide intervals): a prompt for review, not a trigger.

## Quick start
Needs Linux or macOS, Python 3, and `make`. Full walkthrough with troubleshooting: `docs/GETTING_STARTED.md`.
```
make setup                          # 1. create the environment and install packages (about 3 minutes)
make guide                          # 2. checklist: what is ready, and the next step (make guide-demo: for the offline demo)
make adduser NAME="Your Name"       # 3. create an officer account (you choose the password)
make demo                           # 4. offline demo: open http://localhost:8000, sign in, take the tour
make test                           # 5. all tests and the number check (18 + 112 numbers + 97), about a minute
```
For real use: `make refresh` (pull the latest data, needs internet) then `make serve`. `make` on its own lists every command.
Without `make`, the plain commands are in `docs/GETTING_STARTED.md` and `prototype/README.md`.
Tested on Linux only; macOS should work; Windows is not supported (the audit log uses file locking from the Unix standard library).
To rebuild every result from the frozen data: `make reproduce` (about 10 minutes; it rewrites `analysis/results/`). Details: "Reproduce" in `analysis/RESULTS.md`.

## Data and attribution
- Attendance: Public Health Scotland, [Weekly A&E Activity and Waiting Times](https://www.opendata.nhs.scot/dataset/weekly-accident-and-emergency-activity-and-waiting-times).
  Contains public sector information licensed under the [Open Government Licence v3.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/).
  Aggregated hospital counts only; no patient-level data.
- Weather and air quality: [Open-Meteo.com](https://open-meteo.com/) (ERA5-Land, CAMS, forecast and Previous Runs APIs), licensed
  [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The free service is for non-commercial use only; review the terms before any operational use.
  Citation: Zippenfenig, P. (2023). Open-Meteo.com Weather API. Zenodo. https://doi.org/10.5281/ZENODO.7970649
- This is a student research prototype. It is not endorsed by Public Health Scotland or the NHS.
- Frozen analysis data are in `analysis/data/`; the prototype's live pulls go to `prototype/data/` (not committed).

## Status, limits and licence
- **Not validated or tried by staff.** Nobody outside the project has run the tool, no hospital staff have used it, and it is not clinically validated.
  At GRI the weather gain is inconclusive and, with forecast weather, falls to 13.2%, below the 15% target set in advance.
- **AI assistance.** Part of the code, analysis and draft text was produced with AI assistance (Claude Code). See `docs/HANDOVER.md`, section 4.
- **Personal data.** The report title page (`report/`) carries the student's name and ID. `archive/` and `docs/admin/` (module papers, other
  students' sample reports) are git-ignored on purpose and are not in this repository.
- **Licence.** None has been chosen, so the code is under default copyright (all rights reserved). The data and the Open-Meteo output have their own terms (see above).
