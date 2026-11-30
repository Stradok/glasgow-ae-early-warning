# Knowledge base: "A&E Pressure Early Warning" (Honours project MHW225671)

Purpose of this file: everything needed to narrate an animated explainer video about the project, and to close the video with
how the project was done. Facts only. Every number below comes from the project's own result files
(`analysis/RESULTS.md`, `analysis/results/`) or from the two dashboard screenshots. Use nothing that is not written here.

Goal of the video: explain what the project is, what the tool does, how it was built and tested, how well it works, its limits,
and, at the end, how the project was carried out from start to finish.

---

## 0. Assets (all on this computer)

Folder: `~/Videos/ae_demo_assets/`

| File | What it is |
|---|---|
| `~/Videos/AE_Early_Warning_Demo.mp4` | Existing silent 80-second video (1920x1080, 30 fps), 9 slides with cross-fades and a slow zoom. No narration. |
| `slides/s1.png` to `s9.png` | The 9 slides as 1920x1080 images (dark theme; blue = normal, orange = High/decision, green = good). |
| `screenshots/dashboard_forecast_and_cards.png` | Screenshot of the tool: forecast for week ending 2026-10-18, summary strip, three hospital cards. |
| `screenshots/decided_alerts_and_audit_log.png` | Screenshot: "Decided alerts" row, "Audit log" with integrity check passed. |
| `charts/fig_mae.png`, `fig_robustness.png`, `fig_temperature_effect.png`, `fig_forecasts.png`, `fig_horizon.png`, `fig_importance.png`, `fig_data_overview.png` | The study's figures (also in the project at `analysis/figures/`). |
| `build_slides.py`, `make_video.py` | Scripts that made the silent video (Pillow + ffmpeg; slide durations are the list `durs` in `make_video.py`). |

Project folder (source of everything): `~/Desktop/Gyraq Projects/Ahmers Project/Ahmer's Project-20261102T075337Z-1-001/Ahmer_s Project`
Public code repository: https://github.com/Stradok/glasgow-ae-early-warning

The silent video's slides, in order (durations in seconds): 1 Title (7), 2 What it does (10), 3 The data and the model (9),
4 The dashboard (11), 5 Reading one card: GRI (11), 6 A person decides, everything is logged (11), 7 How well does it work (11),
8 Limits (9), 9 Closing (8). A closing section about "how the project was done" does not exist yet as slides.

---

## 1. The project in one sentence and one paragraph

**One sentence:** The tool forecasts next week's A&E attendance at three Glasgow hospitals from past attendance and weather, and a
High forecast creates an alert that a named officer must approve before anything is released.

**Paragraph:** Hospital emergency departments have busy and quiet weeks. This project asks whether past attendance plus the weather
can forecast next week's attendance at three Glasgow hospitals, and whether that forecast can be turned into an early warning that
a person controls. It has two halves: a **study** (does weather improve a one-week-ahead forecast?) and a **prototype tool**
(forecast, risk label, human approval, tamper-evident log). The tool is decision support. It is a student prototype, not
clinically validated, not tried by hospital staff, and not endorsed by Public Health Scotland or the NHS.

Module: Honours project MHW225671. Deadlines: interim report 6 Nov 2026 (passed); initial prototype 27 Nov 2026; final report
9 Apr 2027, 3pm (about 10,000 words); recorded presentation 15 Apr 2027, 3pm.

---

## 2. The hospitals

| Code | Name | Note |
|---|---|---|
| QEUH | Queen Elizabeth University Hospital | Main adult hospital. Primary hospital for the study. |
| GRI | Glasgow Royal Infirmary | Main adult hospital. Primary hospital for the study. |
| RHC | Royal Hospital for Children | Secondary / exploratory in the study. |

---

## 3. Data

**Attendance:** Public Health Scotland (PHS) "Weekly A&E Activity and Waiting Times" open data. One number per hospital per week:
total unplanned A&E attendances. 609 weeks, from 22 Feb 2015 to 18 Oct 2026 (Monday-to-Sunday weeks). Smallest weekly total 209,
largest 2,252. No breakdown by age, sex, diagnosis or deprivation is used. Licence: UK Open Government Licence v3.0.
PHS publishes each week's figures about nine days after the week ends. The dataset is frozen at the week ending 18 Oct 2026 so
results can be reproduced. (A later refresh revised one value: QEUH week ending 18 Oct 2026 was 2019 in the frozen data and 2026
after refresh, so the last test week is provisional.)

**Weather and air quality:** Open-Meteo.com. Historical weather is ERA5-Land reanalysis (modelled, not station records); air quality is
CAMS (modelled, not measured); for the tool's live forecast, Open-Meteo's forecast API; for testing with real forecasts, its
"previous runs" archive of ECMWF forecasts (available only from March 2024). One weather grid cell is used for all hospitals.
Licence: Creative Commons CC BY 4.0. Free API is for non-commercial use, which includes public research at public institutions
and educational use. Citation: Zippenfenig (2023), doi:10.5281/ZENODO.7970649.

**Credits that must appear:** "Contains public sector information licensed under the Open Government Licence v3.0."
and "Weather data by Open-Meteo.com (CC BY 4.0)". Also: a student research prototype, not endorsed by Public Health Scotland or the NHS.

**Original plan vs what was built:** the original proposal was about daily heat-related illness. That daily, condition-level data is
not public, so the project moved to weekly attendance totals from the open data. (This topic change still needs the supervisor's
sign-off.)

---

## 4. Method (the study)

**Inputs (features):** attendance last week, two weeks ago and a year ago; time of year; Scottish bank holidays (Scottish calendar,
not local holidays or school terms); weather (temperature, humidity, rain, air quality); "hot day" and "cold day" counts defined from
pre-2024 data (18.3 degrees C and -0.7 degrees C).

**Models:**
- B1 seasonal naive (same week last year); B2 last week ("same as last week").
- M1 GAM without weather. M2 GAM with weather and air quality. **M2t GAM with temperature only (the model the tool uses).**
- M3 XGBoost with all features (mean of 3 runs); M3a XGBoost without weather.
- A GAM (generalised additive model) is an explainable statistical model: each factor's push on the forecast can be shown.

**Testing ("rolling origin"):** 146 test weeks (7 Jan 2024 to 18 Oct 2026). For every test week, each model is re-fitted using only
earlier weeks, then forecasts one week ahead, exactly as real use would. Hyper-parameters are re-tuned every 26 weeks using only the
data available then. Automated tests check that no forecast can see the future (at 1, 2 and 4 weeks ahead).

**Statistics:** Diebold-Mariano tests compare forecast errors, two-sided, 5% level, with Holm correction across QEUH and GRI
(a correction for making several comparisons). A Newey-West check allows for correlated errors. About 540 tests were run in total.
RHC results are exploratory and uncorrected.

**Hypotheses:** H1 weather adds value over the same model without weather. H2 the model beats the simple baselines.
A practical target of 15% improvement over "last week" was set (still to be agreed with the supervisor).

**Important detail:** the main tests give the models the *observed* weather of the target week (a "nowcast"). The forecast-weather
test then checks what happens with real weather forecasts instead.

---

## 5. Results

Accuracy is measured as MAE, the average size of the forecast error in attendances per week (lower is better).

| MAE, one week ahead, observed weather | QEUH | GRI | RHC |
|---|---|---|---|
| B1 seasonal naive | 84.6 | 79.8 | 105.6 |
| B2 same as last week | 70.6 | 68.1 | 96.8 |
| M1 GAM, no weather | 62.8 | 61.5 | 91.0 |
| M2 GAM with weather | 54.7 | 57.2 | 83.3 |
| M3 XGBoost, all features | 53.1 | 57.7 | 85.0 |
| M3a XGBoost, no weather | 56.7 | 60.2 | 86.7 |

- **H2 supported:** M2 beats "same as last week" by **22.5% at QEUH and 16.0% at GRI** (both Holm p < 0.001); 13.9% at RHC (exploratory).
- **H1 supported at QEUH, inconclusive at GRI:** weather adds a **12.9%** improvement over the same model without weather at QEUH
  (MAE 54.7 vs 62.8, Holm p < 0.001). At GRI it is 7.1% (57.2 vs 61.5), plain p = 0.054, so not significant at 5%; a Newey-West
  check gives p = 0.024 and 0.015. GRI is therefore inconclusive.
- **Weather accounts for about half of the QEUH improvement over last week:** M1 alone gives 11.1%, M2 gives 22.5%; the rest comes
  from calendar and earlier-attendance terms.
- **XGBoost is no better than the GAM** at one week ahead (p = 0.935). So the explainable GAM was kept.

**Which factors matter (ablation):** temperature carries the whole gain. Temperature only: QEUH 54.9 (vs all-weather 54.7, no weather 62.8).
Air quality only 62.2, humidity and rain only 62.8: they add nothing. **Placebo:** feeding the model last year's weather for the
same week removes the gain (QEUH 61.8 vs 62.8 with no weather), so it is the week-specific temperature that helps.
The signal is mainly the week-to-week change in temperature: about 9.6 more attendances at QEUH and 9.8 at GRI for each degree a
week is warmer than the previous one (about 0.5% of a week's attendance). This is an association, not proof of cause; test-period
temperatures stayed below 18 degrees C, so it says nothing about heatwaves. No infection data (e.g. flu) were available.

**With real weather forecasts (135 of the 146 weeks, from March 2024):**
| MAE | QEUH | GRI | RHC |
|---|---|---|---|
| M1 no weather | 62.4 | 62.9 | 90.7 |
| M2 observed weather | 54.5 | 57.3 | 83.0 |
| M2 forecast weather | 54.4 | 59.9 | 84.3 |
| M2t temperature only, forecast weather | 54.3 | 60.0 | 83.3 |

QEUH keeps the whole gain (22.8% better than last week). **GRI keeps only part: 13.2% better than last week, below the 15% target.**
The temperature-only model M2t is as good as M2 with forecast weather, so the tool uses M2t (it needs only a temperature forecast,
which exists for the coming week). **That choice was made after seeing the results (post hoc); M2 is the pre-specified model.**

**Alerts** ("High" = forecast above the 90th percentile of the previous 52 weeks), M2t, observed weather, 146 weeks:
| | Precision (alerts that were right) | Recall (busy weeks caught) | False alarms a month |
|---|---|---|---|
| QEUH | 0.64 | 0.33 | 0.12 |
| GRI | 0.50 | 0.41 | 0.33 |
| RHC (exploratory) | 0.75 | 0.60 | 0.12 |

With real forecast weather: QEUH 0.62 / 0.38, GRI 0.46 / 0.46, RHC 0.86 / 0.67. Summary wording to use: **at the two adult hospitals
alerts catch about a third to a half of unusually busy weeks, and roughly half to two-thirds of High alerts were right.**
The High alert is about 2.4 to 4.5 times more precise than a random alert. Its advantage over simply repeating last week is fewer
false alarms at QEUH, not more catches. Each row rests on only 11 to 26 alerts, so the intervals are wide. The Medium tier is only
modestly informative, so the tool keeps Medium as watch-only with no approval step.

---

## 6. The tool (prototype)

**Workflow:** (1) get a forecast; (2) one card per hospital with a risk label; (3) a High forecast creates an alert; (4) a named
officer approves, or rejects with a reason; (5) only an approved alert can be released as a message; (6) everything is logged.

**Risk label:** the forecast is compared with the 75th and 90th percentile of the previous 52 weeks. Above the 90th (busier than about
9 in 10 recent weeks) is High; above the 75th (busier than about 3 in 4) is Medium; otherwise Low. High is about level, not change.

**Approval rules (enforced in code and covered by tests):** an alert starts pending; a decision needs a named, logged-in officer; a
rejection needs a written reason and is final for that hospital and week; an alert is decided only once; only an approved alert can be
released; the release is logged before the message file is written.

**Audit log:** append-only; each line is hashed together with the previous one (a chain), so editing history is detectable. If the
integrity check fails, decisions are blocked. It does not stop a determined attacker, and the documentation says so.

**Security and design:** runs only on the user's own computer (127.0.0.1), plain HTTP on localhost; officer accounts with salted
scrypt password hashes (10 to 200 characters), file mode 600; login sessions; protection against cross-site request forgery;
lock-out after 5 wrong passwords for 60 seconds; a content-security policy. Built with the Python standard library only (no web framework).
Linux and macOS only. Uses the same model code as the study, imported not copied; a test checks that the features match.

**Modes:** real mode pulls the latest PHS and weather data ("about a minute") and forecasts the week after the last published week.
**Demo mode** is offline: it replays the week ending 18 Oct 2026 as if it were the forecast, and writes to a separate demo log.
The tool also has a command-line version of everything and a **guided 8-step tour** (Welcome, Get a forecast, One card per hospital,
How unusual is it, Why this forecast, Your decision, Everything is logged, Know the limits).
A startup checker (`make guide`) tells a newcomer what is ready and what to do next.

**The two screenshots (demo mode, forecast computed 22 Nov 2026):**
- Summary strip: 1 high, 0 medium, 2 low, 0 alerts waiting (after the approval).
- QEUH: **Low**, "within the normal range", forecast **1,953**, up 26 (+1.3%) on last week's 1,927. Drivers: attendance two weeks ago +56,
  last week +54, time of year +16, mean temperature last week -7, unusually warm days this week -6.
- GRI: **High**, "unusually busy: needs an officer's decision", forecast **1,827**, down 1 (-0.1%) on last week's 1,828. Drivers:
  attendance last week +123, two weeks ago +50, time of year +23, unusually warm days this week -8, mean temperature this week +7.
  Alert `26a121fb`: approved.
- RHC: **Low**, forecast **1,442**, down 11 (-0.7%) on last week's 1,453. Drivers: attendance last week +147, two weeks ago +23,
  mean temperature this week +13, unusually warm days -10, mean temperature last week -9.
- Why GRI is High while flat on last week: High is a level, not a change. The forecast sits above the 90th percentile band of the
  last 52 weeks because last week was already very busy.
- Chart: the line is the last 52 weeks, the white dot is the forecast, shaded bands are the 75th and 90th percentiles.
  Driver bars: red pushes the forecast up, blue pushes it down (in attendances above or below a typical week).
- Second screenshot: "Decided alerts": alert 26a121fb, GRI, week ending 2026-10-18, status approved, by Amman (a test officer
  account used for the demo), with a "Release message" button still to press. Audit log: "created" 2026-11-22 11:27:39 UTC and
  "approved" 11:30:41 UTC by Amman; banner "Audit log integrity check: passed."

---

## 7. How the project was done (for the closing section)

Stages in order. Dates are known only where stated.

1. **Question and plan.** Started from a proposal on daily heat-related illness. Because that data is not public, moved to weekly
   attendance totals from open data and named the hypotheses (H1, H2) and the primary comparisons before reading results.
   An interim report was written (due 6 Nov 2026) with LaTeX, PDF and Word versions.
2. **Data pipeline.** Pulled attendance from the PHS open-data API and weather/air quality from Open-Meteo, aggregated to
   Monday-to-Sunday weeks, merged into one dataset (609 weeks), and froze it at the week ending 18 Oct 2026.
3. **Models.** Built simple baselines first, then GAMs without and with weather, then XGBoost.
4. **Fair testing.** Rolling-origin evaluation over 146 weeks with weekly re-fitting, plus statistical tests with correction for
   multiple comparisons. Wrote automated tests that prove forecasts cannot see the future.
5. **Digging into why.** Ablation (which weather variable matters), a placebo using last year's weather, flagged-week and
   longer-horizon checks, and a test with real archived weather forecasts.
6. **Alerts.** Defined High/Medium/Low from the previous 52 weeks and measured how often alerts were right and how many busy
   weeks they caught.
7. **Independent review.** A separate review of the code and the claims found problems that were fixed: wording of the temperature
   effect, wording of the alert claims, a look-ahead in the flag rule, hardening of the log, and demo runs separated from the real log.
   A script, `check_results.py`, confirms that every number quoted in the results write-up (112 of them) matches the result files.
8. **Prototype.** Built the command-line tool, then a local web page with officer login, approval, release and audit log, then a
   guided tour. Independent reviews of the login code and of the interface were done and their findings fixed. The web page was checked
   by hand in a browser on 15 Nov 2026.
9. **Ethics and data terms (mid-November 2026).** A lecturer's email (16 Nov) said public data needs evidence that its licence allows
   the use and that it is aggregated or anonymised. Evidence was prepared (Open Government Licence, PHS disclosure protocol,
   Open-Meteo terms; no human participants; smallest weekly count 209). Credits were added to the tool's pages on 17 Nov.
   The student still has to submit the ethics application.
10. **Packaging and handover (17 Nov 2026 onward).** Organised the repository, added short `make` commands, a start-up guide,
    getting-started and architecture documents, a handover note and a project guide file; published the code on GitHub; verified a fresh
    clone sets up, passes the tests (18 analysis, 112 numbers confirmed, 97 prototype) and serves the demo.
11. **This video (22 Nov 2026).** Screenshots of the working demo were turned into the explainer slides.

**Design choices and the alternatives rejected:**
| Choice | Why | Rejected |
|---|---|---|
| Weekly counts, three hospitals | What the open data supports | Daily heat-illness data (not public) |
| GAM as the tool's model | Shows each factor's effect, so the tool can explain a forecast; as good as XGBoost here | XGBoost (harder to explain, no gain) |
| Temperature-only model M2t in the tool | Temperature carries the gain; a temperature forecast exists for next week | Full weather model M2 (note: M2t was chosen after seeing results) |
| Rolling-origin testing | Copies real use: forecast, learn the truth, forecast again | A single train/test split |
| Standard-library web server | No extra software to install or audit for a local prototype | Flask or Django |
| Hash-chained log | Makes casual tampering visible without a database | A database (more moving parts) |
| Local only (127.0.0.1) | A prototype with passwords over plain HTTP must not be reachable from a network | Hosting it |

**Size of the work:** about 1,700 lines of analysis code, seven prototype modules (`alert_tool.py`, `engine.py`, `alerts.py`,
`users.py`, `webapp.py`, `ui.py`, `data_access.py`), 18 analysis tests and 97 prototype tests.

**Disclosure (must not be contradicted):** part of the code, analysis and draft text in this project was produced with AI assistance
(Claude Code). The university's rules on AI-assisted writing have not yet been checked. Do not say or imply the work was done
without AI assistance.

---

## 8. Limits (state plainly)

1. Alerts miss many busy weeks: about a third to a half caught at the two adult hospitals. No alert does not mean all is well.
2. Association, not cause. Warmer weeks may coincide with school terms, infection waves or events. Infections are not in the model.
3. At GRI the weather benefit is inconclusive and, with real forecast weather, falls to 13.2% (below the 15% target).
4. One city, one test period of 146 weeks, one weather grid cell, weekly totals only.
5. Not a real-time evaluation: PHS publishes about nine days after a week ends, so a real operator would forecast from older data.
6. Weather is reanalysis and air quality is modelled, not measured.
7. The temperature-only model was chosen after seeing the results (post hoc).
8. Prototype only: runs on one computer, nobody except the developer has run it, no hospital staff have tried it, plain HTTP on
   localhost, no password reset, Linux and macOS only, not clinically validated, not deployed anywhere.
9. Supervisor sign-offs are still outstanding: the topic change, the base paper (Murtas et al., 2022, provisional), the hypotheses and
   15% target, the ethics position, and the use of the post-hoc model M2t.

## 9. Do NOT say

- That it is clinically validated, proven, accurate enough for use, or used in a hospital.
- That hospital staff tested it, or that Public Health Scotland or the NHS endorse it.
- That temperature causes busier weeks, or that it predicts heatwave effects.
- That the Medium tier triggers approval (it is watch-only).
- Any number that is not in this file. Do not put the student's name or student ID in the video.
- That the ethics application is approved, or that the supervisor has signed off (neither is confirmed).

## 10. Plain-English glossary

- **A&E attendance:** a visit to an accident and emergency department.
- **Forecast / one week ahead:** predicting the coming week from what is known on the Sunday before.
- **Baseline:** a very simple forecast to beat, such as "same as last week".
- **MAE:** the average size of the error, in attendances per week.
- **GAM:** a statistical model made of separate, readable curves, one per factor.
- **XGBoost:** a machine-learning model; strong but harder to explain.
- **Rolling origin:** replaying history week by week, re-training each time using only the past.
- **Percentile (75th / 90th):** busier than 75% / 90% of the last 52 weeks.
- **Precision / recall:** how many alerts were right / how many busy weeks were caught.
- **Placebo test:** a check that feeds the model the wrong-year weather to see if the benefit disappears.
- **Nowcast:** using the weather that actually happened in the target week, rather than a forecast.
- **Holm correction:** an adjustment so that running many tests does not produce false positives.
- **Audit log / hash chain:** a record where each entry is linked to the one before, so edits show.
- **Open Government Licence:** the UK licence that lets anyone reuse public-sector data with credit.

## 11. Where to verify any fact

`analysis/RESULTS.md` (all results and caveats), `analysis/results/results_tables.md` (generated tables),
`docs/ARCHITECTURE.md` (design), `docs/PROJECT_STATUS.md` (status), `docs/ethics_evidence.md` (data terms),
`prototype/README.md` (tool and limits), `docs/HANDOVER.md` (what is finished and unfinished).
