# Project brief for an AI assistant

Give this one file to Claude, ChatGPT or any other assistant to explain the whole project: what was proposed, what was done,
what changed, what is ready, and what was handed over as the prototype. Position as of **30 November 2026**.

## 0. Instructions to the AI reading this
- Treat this file as the facts. Do not invent results, features, approvals, dates or citations. If something is not here, say so.
- "Not confirmed" means nobody has verified it. Do not turn it into "done".
- Do not describe the tool as accurate, clinically validated, tried by hospital staff, or endorsed by Public Health Scotland or the NHS.
- Temperature is a **predictive association**, not a proven cause.
- This is an assessed university project. The university labels each assessment **G** (AI guided), **N** (AI not permitted) or
  **S** (secure conditions). This module's label is **not yet known**. Do not draft text to be submitted until the user confirms
  the label and what it allows. Explaining, checking and teaching the project is the safe use.
- Later changes live in the repository (`docs/PROJECT_STATUS.md`). If you can read it and it disagrees with this file, trust it.

## 1. At a glance
| | |
|---|---|
| Module | Honours Project MHW225671, 2026-27, Department of Computing |
| Student | Muhammad Ahmer Khalid |
| Title (interim report) | Forecasting Weekly Accident and Emergency Attendance in Glasgow from Weather and Air-Quality Data: Towards an AI-Enhanced Early Warning System |
| In one line | Forecasts next week's A&E attendance at three Glasgow hospitals from past attendance and weather, and lets a named officer approve any "unusually busy" alert |
| Hospitals | QEUH (Queen Elizabeth University Hospital), GRI (Glasgow Royal Infirmary); RHC (Royal Hospital for Children) is secondary and exploratory |
| Code | https://github.com/Stradok/glasgow-ae-early-warning (public) |
| State | Analysis and prototype built and tested. Final report not written. |

## 2. What was originally proposed
There are two earlier documents.

### 2.1 Module proposal (Research Skills and Professional Issues)
Topic: *AI Enhanced Early Warning System for Climate-Related Health Risks.*
- Aim: detect and predict climate-related health risks (for example heatstroke, respiratory illness, water contamination,
  infectious disease) from hospital records, weather forecasts, satellite data and environmental monitoring devices, using machine
  learning.
- Alerts would go to healthcare organisations, emergency services and communities before risks rise.
- Most of the document covers professional, social, legal and ethical issues: privacy and security; reliability; bias between urban
  and rural data; public trust; the digital divide (use several alert channels); alert fatigue; data protection law; liability
  (**decision support with human experts deciding**); licensing; fairness; the environmental cost of AI; misinformation.

### 2.2 Project plan dated 1 November 2026
- Goal: predict **daily** health-risk levels **by district** from weather and air quality; health officers review each alert before
  it is released to the public.
- First version: **heat-related illness in one city**; respiratory and waterborne risks later.
- Models: seasonal naive and Poisson regression baselines; **XGBoost or LightGBM as the main model**; a GAM for explanation.
- Outputs: predicted admissions per district 1 to 3 days ahead, a low/medium/high risk class, main factors.
- Data: Open-Meteo, ERA5 (Copernicus), OpenAQ monitors, hospital admissions from a partner hospital or health department under a
  data-sharing agreement, Pakistan Bureau of Statistics census data.
- Expectations: beat the baseline error by at least 15%; precision, recall and false alarms per month; the error gap between the best
  and worst districts.
- Plan: about 12 weeks (data, models and backtests, officer dashboard, pilot and final report).

## 3. What changed
| Area | Proposed | Done | Reason or note |
|---|---|---|---|
| Health outcome | Daily heat-related illness | **Weekly all-cause unplanned A&E attendance** | Daily condition-level data is not public. The outcome was narrowed to one that open data can measure. |
| Place | Districts of one city | **Three Glasgow hospitals** | Uses Public Health Scotland open data. The district and urban/rural gap was not studied. |
| Horizon | 1 to 3 days | **1 week** (2 and 4 weeks only as unrealistic upper bounds) | The data is weekly. |
| Hospital data | Partner agreement | **Public Health Scotland weekly open data** | No agreement, no patient data. |
| Weather | Open-Meteo and ERA5 (Copernicus) | **ERA5-Land through Open-Meteo**, plus archived forecasts | One weather point for the city. |
| Air quality | OpenAQ monitors | **Modelled CAMS data through Open-Meteo** | Modelled, not measured. |
| Population and vulnerability data | Census | **None used** | |
| Satellite and sensor data | Module proposal | **Not used** | |
| Baselines | Seasonal naive, Poisson | **Seasonal naive and "same as last week"** | No separate Poisson baseline. |
| Main model | XGBoost or LightGBM | **GAM**; XGBoost kept as comparison, LightGBM not used | XGBoost was no better one week ahead, and a GAM can explain each forecast. |
| Tool's model | Main model | **Temperature-only GAM (M2t)** | Chosen **after** seeing the results (post-hoc). |
| Alerts to the public | Release to the public, several channels | **A released message is written to a file** after approval; nothing is sent | Prototype scope. |
| Pilot and feedback | Planned | **Not done** | No participant testing; it would need ethics approval. |
| 15% target | At least 15% better than baseline | Kept as a proposed practical threshold, **not yet agreed with the supervisor** | Met at QEUH and GRI with observed weather, at QEUH only with forecast weather. |

## 4. Research question and hypotheses (interim report)
To what extent can machine-learning models using weather and air-quality data forecast weekly A&E attendances at QEUH and GRI more
accurately than seasonal and last-week baselines and than the same model without weather, and which environmental factors
contribute most?
- **H1 (weather adds value):** one week ahead, the model with weather and air quality (M2) has lower mean absolute error (MAE) than
  the same model without them (M1); each hospital, Diebold-Mariano test, 5% level, Holm-corrected for the two hospitals.
- **H2 (beats the baselines):** M2 has lower MAE than both the seasonal-naive and the last-week baseline.

Provisional base paper: Murtas et al. (2022). It has no supervisor sign-off.

## 5. What was done
### 5.1 Data
609 weeks (22 Feb 2015 to 18 Oct 2026) of unplanned A&E attendance, one total per hospital per week (smallest 209, largest 2,252),
with weekly weather and air quality. The dataset is frozen at 18 Oct 2026.

### 5.2 Models
| Code | Model |
|---|---|
| B1 | Seasonal naive |
| B2 | Same as last week |
| M1 | GAM without weather: attendance last week, two weeks ago and last year, time of year, bank holidays |
| M2 | M1 plus weather and air quality (the pre-specified model) |
| M2t | M1 plus temperature only (used by the tool) |
| M3, M3a | XGBoost with and without weather (mean of 3 seeds) |

### 5.3 Testing
146 test weeks (7 Jan 2024 to 18 Oct 2026), rolling origin with an expanding window, every model re-fitted every week on earlier
data only; hyper-parameters re-tuned every 26 weeks. Also: ablation, a "last year's weather" placebo, flagged-week and longer-horizon
checks, a Newey-West variance check, a test with real archived weather forecasts (135 weeks from March 2024), and alert
evaluation. About 540 tests were run; the Holm correction covers only the two hospitals within each comparison.

## 6. Results
### 6.1 MAE, one week ahead, observed weather of the target week (lower is better)
| Model | QEUH | GRI | RHC |
|---|---|---|---|
| B1 | 84.6 | 79.8 | 105.6 |
| B2 | 70.6 | 68.1 | 96.8 |
| M1 | 62.8 | 61.5 | 91.0 |
| M2 | 54.7 | 57.2 | 83.3 |
| M3 | 53.1 | 57.7 | 85.0 |
| M3a | 56.7 | 60.2 | 86.7 |

- **H2 supported with observed weather:** M2 beats last week by 22.5% (QEUH) and 16.0% (GRI); RHC 13.9% (exploratory).
- **H1 supported at QEUH** (12.9% lower error than M1, Holm p < 0.001). **GRI inconclusive** (7.1%, p = 0.054; Newey-West p = 0.024
  and 0.015).
- Temperature carries the whole gain; air quality, humidity and rain add nothing. The placebo removes the gain.
- The signal is mainly the week-to-week change in temperature: about 9.6 (QEUH) and 9.8 (GRI) more attendances per degree warmer
  than the week before. Test-period temperatures stayed below 18 °C, so nothing can be said about heatwaves.
- XGBoost is no better than the GAM one week ahead.

### 6.2 With real forecast weather (135 weeks)
- QEUH keeps the gain: 22.8% better than last week (M2).
- GRI keeps only part: 13.2% better than last week (M2), **below the 15% target**, and no longer significant against M1 (p = 0.252).
- The tool's model M2t is as good as M2 with forecast weather (MAE 54.3 QEUH, 60.0 GRI, 83.3 RHC).

### 6.3 High alerts for the tool's model (M2t)
High means above the 90th percentile of the previous 52 weeks.

| | QEUH precision / recall | GRI | RHC |
|---|---|---|---|
| Observed weather (146 weeks) | 0.64 / 0.33 | 0.50 / 0.41 | 0.75 / 0.60 |
| Forecast weather (135 weeks) | 0.62 / 0.38 | 0.46 / 0.46 | 0.86 / 0.67 |

At the two adult hospitals the alerts catch only about a third to a half of high weeks. Intervals are wide (11 to 26 alerts per row).
Against "same as last week", the advantage at QEUH is fewer false alarms, not more catches; no clear advantage at GRI. The Medium
tier is only modestly informative and is watch-only.

### 6.4 Limits that must be stated
One city, one period, one weather point; weekly totals with no diagnoses; no infection data; not a real-time evaluation (Public
Health Scotland publishes with a delay); the ablation and the choice of M2t are post-hoc; many tests, and the Diebold-Mariano test is
approximate for nested models; weather is reanalysis and air quality is modelled; hot/cold thresholds and bank-holiday handling
differ from the interim plan.

## 7. What is ready now
| Item | Where in the repository | State |
|---|---|---|
| Analysis pipeline, models, figures, tables | `analysis/` (write-up `analysis/RESULTS.md`) | 18 tests pass; 112 of 112 quoted numbers confirmed |
| Prototype tool | `prototype/` | 97 tests pass |
| Interim report | `report/main.pdf`, `report/Interim_Report.docx` | Written; submission not confirmed |
| Final report | `report/final_report_PLAN.md`, `report/final/main.tex`, `report/final_report_results_DRAFT.tex` | Plan, empty skeleton and an AI-assisted results draft to be rewritten. **No final text.** |
| Documentation | `docs/` | Handover, architecture, getting started, status, log, demo script, ethics evidence |
| Videos | `docs/video/` (scripts); video files in the owner's private repository | A short silent slide video and a 13-minute narrated slide video. Not a live demo. The narrated one wrongly says the final report is 4,000 words. |

Tests were last run on 30 November on Linux with Python 3.14.4. macOS is untested; Windows is not supported.

### 7.1 How the tool works
1. Pulls attendance and weather (or uses frozen data in offline demo mode, which replays the week ending 18 Oct 2026).
2. Re-trains M2t and forecasts the next week for each hospital.
3. Labels the forecast against the previous 52 weeks: above the 90th percentile High, above the 75th Medium, else Low.
4. Shows drivers: each model term's push on the forecast.
5. Only High creates an alert. A logged-in officer approves it, or rejects it with a reason (final for that hospital and week).
6. Release is a separate step after approval and writes a message file.
7. Every action goes into an append-only, hash-chained audit log; if the integrity check fails, decisions are blocked. Removal of the
   last lines, or a full rewrite with valid hashes, is not detected.

Interfaces: command line and a local web page (127.0.0.1 only, scrypt password hashes, sessions, CSRF protection, lock-out after
5 wrong passwords for 60 seconds, 8-step guided tour). Standard-library web server. Main files: `engine.py`, `alerts.py`,
`users.py`, `webapp.py`, `ui.py`, `data_access.py`, `alert_tool.py`.

Demo result: QEUH 1,953 (Low), GRI 1,827 (High, although last week was 1,828, because High is about level, not change), RHC 1,442 (Low).

Run it: `make setup`, `make adduser NAME="..."` (in a normal terminal), `make demo`, `make test`.

## 8. What was handed over as the initial prototype
Prepared 25 November 2026 for the 27 November deadline and handed over to be forwarded to the student. **Submission not confirmed.**

`Prototype.zip` (release `initial-prototype`:
https://github.com/Stradok/glasgow-ae-early-warning/releases/tag/initial-prototype, SHA-256
`31d5d81237581345c2899a44a25eee3833b3f20297d89831f9cdd0afea30f98d`) contains:
- `README.md` and `Makefile` (run instructions, limits, credits, AI assistance statement);
- `Initial Prototype Report.docx` and `.pdf`, 3 pages: purpose; what is built; how it was checked; known limits; what is planned for
  the final submission (deliverables, candidate software improvements to agree with the supervisor, what is not planned);
- `prototype/`: the tool and its 97 tests;
- `analysis/`: only `forecast_lib.py`, `build_dataset.py`, `requirements.txt` and two frozen data files.

**Not in it:** the full analysis and results, the interim report, videos, ethics papers.

## 9. What remains
| Item | Due or state |
|---|---|
| Confirm the prototype submission; be able to run, explain and demo it | Deadline 27 Nov passed |
| Ethics application | Form reads as "approval required" (public datasets and AI use). Filled draft handed over **unsigned** on 24 Nov; it states that analysis began before submission. Signatures, submission, approval and the Decision Tool outcome **not confirmed** |
| AI label G, N or S | Not known; needed before writing |
| Supervisor sign-offs: topic change, base paper, hypotheses and 15% target, post-hoc M2t; also SDGs, demo and poster arrangements | None recorded |
| Final report, 9 Apr 2027, 3pm | About 10,000 words (9,000 to 11,000; over 11,000 loses 10% of the mark), excluding abstract, contents, figures, tables, references, appendices |
| Recorded presentation, 15 Apr 2027, 3pm | Not started |
| Code zip through Grade Centre, Turnitin copy | With the final report |
| Read key papers in full; update interim introduction, literature and methods | Only abstracts were checked |
| Choose a licence or none; decide whether the student's details stay in the public repository | Open |

Final report chapters: Abstract (250 to 350 words); 1 Introduction; 2 Literature and Technology Review (updated); 3 Execution;
4 Evaluation and Discussion; 5 Legal, Social, Ethical and Professional Issues (exact title); 6 Conclusions and Further Work.
Marks: Execution 45; Evaluation, discussion, conclusions and further work 25; Literature update 10; Abstract 5; LSEP 5; Format and
referencing 5; Supervisor's effort mark 5.

## 10. AI assistance and credits
Part of the code, tests, analysis, documentation, draft text and videos was produced with AI assistance (Claude Code and Claude).
The student must disclose this as the assessment's AI rules require and be able to explain the work.

Attendance data: Public Health Scotland, Weekly A&E Activity and Waiting Times; contains public sector information licensed under the
Open Government Licence v3.0. Weather and air quality: Open-Meteo.com, CC BY 4.0, free for non-commercial use.
