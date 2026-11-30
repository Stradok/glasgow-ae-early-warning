# A&E Pressure Early Warning: narration script
Narration (ElevenLabs voice: Alice) for AE_Early_Warning_Narrated.mp4. Every fact is taken from KNOWLEDGE_FOR_CLAUDE_DESKTOP.md.

## 00:00  Title

This is A&E Pressure Early Warning, an honours project. Hospital emergency departments have busy weeks and quiet weeks. The question is simple. Can past attendance and the weather forecast next week's A&E attendance at three Glasgow hospitals? And can that forecast become an early warning that a person controls? The project has two halves: a study, and a prototype tool built on it.

## 00:28  What it does

Here is what the tool does, in five steps. First, it takes open data: the weekly count of A&E attendances from Public Health Scotland, plus daily weather and air quality from Open-Meteo. Second, a model forecasts next week's attendance for three hospitals: the Queen Elizabeth University Hospital, Glasgow Royal Infirmary, and the Royal Hospital for Children. Third, each forecast gets a risk label, Low, Medium or High, by comparing it with the last 52 weeks. Fourth, only a High forecast creates an alert, and a named officer must approve it, or reject it with a reason. Fifth, only an approved alert can be released as a message, and every step is logged. The software suggests. A person decides.

## 01:20  The data and the model

The data is one number per hospital per week: the total of unplanned A&E attendances. That gives 609 weeks, from February 2015 to October 2026. The data is frozen at the week ending 18 October 2026, so the results can be reproduced. The model is a GAM, a generalised additive model. It is an explainable statistical model, so the tool can show how much each factor pushes the forecast. It uses recent attendance, time of year, Scottish bank holidays and temperature. To test it, we replayed 146 weeks, from January 2024 to October 2026. Each week, the model was re-fitted on earlier weeks only, then forecast one week ahead, just as real use would. Automated tests check that no forecast can see the future.

## 02:19  The dashboard

This is the dashboard. At the top, a summary strip shows how many hospitals are High, Medium or Low, and how many alerts are waiting. Below it is one card per hospital. Each card shows the risk label, the forecast, and how it compares with last week. A chart shows the last 52 weeks. The white dot is the forecast, and the shaded bands mark the 75th and 90th percentiles. Underneath, the drivers show what pushes the forecast. Red pushes it up, blue pushes it down. These are patterns in past data, not proven causes.

## 02:59  The real tool (dashboard screenshot)

Here is the real tool, running in its offline demo mode. It replays the week ending 18 October 2026 as if it were the forecast. The summary shows one High, no Medium, two Low, and no alerts waiting. The Queen Elizabeth is Low, at 1,953, up 26 on last week. The Royal Hospital for Children is Low, at 1,442, down 11. And Glasgow Royal Infirmary is High, at 1,827.

## 03:34  Reading one card: GRI

So why is the Royal Infirmary High, when its forecast of 1,827 is almost the same as last week's 1,828? Because High is about level, not change. The forecast sits above the 90th percentile of the last 52 weeks. In other words, it is busier than about 9 in 10 recent weeks, because last week was already very busy. The biggest drivers are last week's attendance, plus 123, the week before, plus 50, and time of year, plus 23. Temperature adds little this week. Showing this helps a person judge whether the alert makes sense.

## 04:17  A person decides

Now the human part. An alert starts as pending. A named, logged-in officer approves it, or rejects it with a written reason. A rejection is final for that hospital and week, and an alert can be decided only once. Approving does not send anything. Releasing the message is a separate step, and it is only possible after approval. These rules are enforced in the code and covered by tests.

## 04:46  Decided alerts and audit log (screenshot)

Here it is in the tool. Under Decided alerts, the Royal Infirmary alert is approved, by a test officer account used for the demo. Below is the audit log. It records when the alert was created and approved, and by whom. The log is append-only, and each line is hashed together with the one before it, like a chain. So if someone edits the history, the integrity check fails, and decisions are blocked. Here, the check has passed. It will not stop a determined attacker, and the documentation says so.

## 05:22  How well does it work?

So how well does it work? Compared with simply assuming the same as last week, the model with weather had a 22.5% lower average error at the Queen Elizabeth, and 16% lower at the Royal Infirmary. Did the weather itself help? At the Queen Elizabeth, yes: a 12.9% improvement over the same model without weather, and statistically significant. At the Royal Infirmary, the result is inconclusive. We also tested with real archived weather forecasts, instead of the weather that actually happened. Then the Royal Infirmary's gain over last week falls to 13.2%, below the 15% target.

## 06:06  Average error by model (chart)

This chart shows the average error of each model, in attendances per week. Lower is better. The grey bars are the simple baselines. The blue bars are the explainable models, without and with weather. The orange bar is XGBoost, a machine-learning model. It was no better than the explainable model, so the explainable one was kept. For alerts, at the two adult hospitals, alerts caught about a third to a half of unusually busy weeks, and roughly half to two-thirds of High alerts were right.

## 06:39  Limits, stated plainly

Here are the limits, stated plainly. Alerts miss many busy weeks, so no alert does not mean all is well. The link with temperature is an association, not proof of cause. Warmer weeks may coincide with school terms, infection waves or events, and infections are not in the model. Test-period temperatures stayed below 18 degrees, so it says nothing about heatwaves. It covers one city and one test period. And it is a prototype on one computer. No hospital staff have tried it. It is not clinically validated, and it is not endorsed by Public Health Scotland or the NHS.

## 07:20  Part 2: How the project was done

Finally, how the project was done, from the original idea to the final tool.

## 07:26  1. Question and plan

It started from a proposal about daily heat-related illness. But that daily, condition-level data is not public. So the project moved to weekly attendance totals from open data. The hypotheses and the main comparisons were named before reading any results. Hypothesis one: weather adds value. Hypothesis two: the model beats the simple baselines. An interim report followed, due on 6 November 2026. The topic change still needs the supervisor's sign-off.

## 08:01  2. Data pipeline

Next came the data pipeline. Attendance came from the Public Health Scotland open-data API, and weather and air quality from Open-Meteo. Everything was grouped into Monday-to-Sunday weeks, merged into one dataset of 609 weeks, and frozen at the week ending 18 October 2026.

## 08:23  3-4. Models and fair testing

Then the models. Simple baselines first, then GAMs without and with weather, then XGBoost. Testing copied real use: forecast a week, learn the truth, then forecast again. This was repeated over 146 weeks, with statistical tests corrected for making many comparisons. Automated tests prove that the forecasts cannot see the future.

## 08:49  5. Digging into why

Next, digging into why. An ablation test tried the weather variables one at a time. Temperature carried the whole gain. Air quality, humidity and rain added nothing. A placebo test fed the model last year's weather for the same week, and the gain disappeared. So it is the week-specific temperature that helps. With real archived weather forecasts, a temperature-only model did as well as the full weather model, so the tool uses it. That choice was made after seeing the results. The full weather model is the one planned in advance.

## 09:25  6-7. Alerts and independent review

Then the alerts. High, Medium and Low were defined from the previous 52 weeks. The project measured how often alerts were right, and how many busy weeks they caught. Medium stays watch-only, with no approval step. Next, an independent review of the code and the claims found problems, and they were fixed. These included the wording of the temperature effect and of the alert claims, a look-ahead in a flag rule, hardening of the log, and keeping demo runs out of the real log. A script now confirms that all 112 numbers quoted in the results write-up match the result files.

## 10:05  8. The prototype

Then the prototype. First a command-line tool, then a local web page with officer login, approval, release and the audit log, and then a guided eight-step tour. The login code and the interface had their own independent reviews, and the findings were fixed. The web page was checked by hand in a browser on 15 November 2026. It runs only on the user's own computer, and uses the Python standard library, with no web framework.

## 10:37  9-10. Ethics, data terms and handover

In mid-November came ethics and data terms. A lecturer said public data needs evidence that its licence allows the use, and that it is aggregated or anonymised. That evidence was prepared: the Open Government Licence, the Public Health Scotland disclosure protocol, and the Open-Meteo terms. There are no human participants, and the smallest weekly count is 209. Credits were added to the tool's pages. The ethics application itself still has to be submitted. Then packaging and handover. The repository was organised, with short commands, guides and a handover note, and the code was published on GitHub. A fresh copy sets up, passes 18 analysis tests, 97 prototype tests and all 112 number checks, and serves the demo.

## 11:31  Design choices

Along the way, a few choices shaped the tool. Weekly counts, because that is what the open data supports. An explainable model instead of XGBoost, because it can explain each forecast, and it was as good here. Rolling-origin testing, instead of a single train and test split. A standard-library web server instead of Flask or Django, so there is nothing extra to install or audit. A hash-chained log instead of a database. And local only, because a prototype with passwords over plain HTTP must not be reachable from a network.

## 12:08  Honest notes and what comes next

Two honest notes to finish. Part of the code, analysis and draft text in this project was produced with AI assistance, using Claude Code. The university's rules on AI-assisted writing have not yet been checked. And supervisor sign-offs are still outstanding, including the topic change, the hypotheses and the 15% target, the ethics position, and the use of the temperature-only model chosen after seeing the results. This video was made from screenshots of the working demo. Next come the initial prototype on 27 November 2026, the final report on 9 April 2027, and the recorded presentation on 15 April 2027.

## 12:56  Closing and credits

To sum up. Open data in. A forecast out. A person decides. The code is public on GitHub. Attendance data contains public sector information licensed under the Open Government Licence, version 3. Weather data is by Open-Meteo, under a Creative Commons licence. This is a student research prototype, not endorsed by Public Health Scotland or the NHS. Thank you for watching.
