# Prompt for Claude Desktop

Paste everything between the two lines, then paste the SCRIPT below it.

---
You are helping a university student finish a narrated explainer video for an Honours project called "A&E Pressure Early Warning".
The silent video already exists (9 slides, about 80 seconds). I want a spoken narration that explains what the project is,
how it was built, how it was tested, and what its limits are, in plain English for a non-expert viewer.

I am giving you a draft SCRIPT, one block per slide. Your job:
1. Improve the wording so it sounds natural when spoken aloud: short sentences, everyday words, first person plural ("we").
   Aim for about 140 words per minute, about 6 to 7 minutes in total.
2. Keep every fact and number exactly as given. Do NOT add numbers, results, names or claims that are not in the script.
   If something feels missing, list it under "Questions" at the end instead of inventing it.
3. Keep the honesty statements. In particular: the tool is not clinically validated; it has not been tried by hospital staff;
   it is not endorsed by Public Health Scotland or the NHS; the temperature link is an association, not proof of cause; the
   temperature-only model was chosen after seeing the results; at one hospital (GRI) the weather benefit is inconclusive.
4. Do not say "hospital staff tested it", "clinically proven", "accurate", or anything that overstates the results.
5. Output a table with these columns: Slide | What is on screen | Narration (spoken text) | Word count | Approx. seconds.
   Put pauses as "[pause]". Put any difficult word in brackets with a pronunciation hint, for example "GAM [gam]".
6. After the table, give: (a) a one-paragraph summary I can use as the video description; (b) up to 5 likely questions a
   marker might ask about the video, with short answers using only the facts in the script; (c) a "Questions" list for me.
7. Tell me honestly that you cannot add audio to the video file yourself unless you have a tool for it. I will record the voice
   (or use a text-to-speech tool) and a separate step will merge it with the video and match each slide's length to the audio.

Facts you may rely on (and nothing else):
- Question: can past attendance plus weather forecast next week's A&E attendance at three Glasgow hospitals, and warn a person
  early when a week looks unusually busy?
- Hospitals: QEUH (Queen Elizabeth University Hospital), GRI (Glasgow Royal Infirmary), RHC (Royal Hospital for Children).
- Data: Public Health Scotland weekly A&E attendance, 609 weeks (22 Feb 2015 to 18 Oct 2026), one total per hospital per week;
  weather and air quality from Open-Meteo. The smallest weekly total is 209, so the data is aggregated and cannot identify people.
- The original idea was daily heat-related illness, but that data is not public, so the project moved to weekly totals.
- Models: simple baselines ("same as last week", seasonal), GAMs (explainable) with and without weather, and XGBoost
  (no gain over the GAM). The tool uses a temperature-only GAM.
- Testing: rolling forecasts over 146 weeks (7 Jan 2024 to 18 Oct 2026); each week the model is re-fitted on earlier weeks only.
- Results: average error 22.5% lower than "same as last week" at QEUH and 16.0% at GRI (observed weather). Weather gain over
  the model without weather: 12.9% at QEUH, statistically significant; at GRI 7.1%, inconclusive. With real archived weather
  forecasts (135 weeks) the GRI improvement over "same as last week" is 13.2%, below the 15% target. Alerts caught about a
  third to a half of unusually busy weeks; at the two main hospitals roughly half to two-thirds of High alerts were right.
- Risk label: forecast compared with the 75th and 90th percentile of the previous 52 weeks. Above the 90th is High, above
  the 75th is Medium. Only High creates an alert.
- Tool: runs only on the user's own computer; hashed passwords, login sessions; a named officer approves or rejects (a reason
  is needed to reject; a rejection is final for that hospital and week); release is a separate step after approval; every action is
  written to a hash-chained audit log, and if the integrity check fails, decisions are blocked.
- Quality checks: 97 automated tests for the tool, 18 for the analysis, and 112 of 112 numbers in the results write-up confirmed
  against the result files.
- Credits: Public Health Scotland data under the Open Government Licence v3.0; weather data by Open-Meteo.com (CC BY 4.0).
- Next: the final report and the recorded presentation.
---

# SCRIPT (draft narration, one block per slide)

Target total: about 6 to 7 minutes (roughly 1,000 words). Read it in your own words.

## Slide 1: Title (about 30 s)
This is A&E Pressure Early Warning, an honours project. The question behind it is simple. Hospital emergency departments in
Glasgow have busy weeks and quiet weeks. Can we use past attendance and the weather to forecast next week, and warn a person
early when a week looks unusually busy? We built a forecasting study, and then a working prototype around it. I'll explain what
it does, how we built it, and how well it works.

## Slide 2: What it does (about 45 s)
Here is what the tool does, in five steps. One: it takes open data, the weekly count of A&E attendances from Public Health
Scotland, plus daily weather and air quality from Open-Meteo. Two: a model forecasts next week's attendance for three
hospitals: the Queen Elizabeth University Hospital, Glasgow Royal Infirmary, and the Royal Hospital for Children. Three: each
forecast gets a risk label, Low, Medium or High, by comparing it with the last 52 weeks. Four: only a High forecast creates an
alert, and a named officer must approve or reject it. Five: only after approval can a message be released. The key idea is that
the software suggests, and a person decides.

## Slide 3: The data and the model, and how we tested it (about 80 s)
Now, how we built it. The project began with a different idea: daily heat-related illness. But that kind of daily, condition-level
data isn't public, so we changed to something we could use openly: weekly attendance totals, one number per hospital per
week. That gave us 609 weeks, from February 2015 to October 2026. We added daily weather and air quality, and built the
inputs: attendance in the last couple of weeks, time of year, Scottish bank holidays, and temperature.
We compared simple baselines, like "same as last week", with statistical models called GAMs, which are explainable, and with a
machine-learning model called XGBoost. XGBoost gave no gain here, so we kept the explainable model. That matters, because
the tool has to say why it made a forecast.
To test it fairly, we replayed history. For each of 146 weeks, from January 2024 to October 2026, the model was re-trained using
only earlier weeks, then forecast one week ahead, just like real use. Nothing from the future is allowed in, and automated tests
check that.

## Slide 4: The dashboard (about 40 s)
This is the dashboard. At the top, a summary: how many hospitals are High, Medium or Low, and how many alerts are waiting.
Below, one card per hospital. Each card shows the risk label, the forecast number and how it compares with last week, a chart of
the last 52 weeks with the forecast as the white dot, and the drivers, which show what is pushing the forecast up or down. Red
pushes up, blue pushes down. These are patterns in past data, not proven causes.

## Slide 5: Reading one card, GRI (about 40 s)
Take Glasgow Royal Infirmary. The forecast is 1,827, almost exactly last week's 1,828, yet the label is High. That's because High
isn't about change, it's about level. The forecast sits above the 90th percentile band of the last 52 weeks, so it is unusually
busy compared with a normal week. The biggest drivers are last week's attendance, plus 123, the week before, plus 50, and time of
year, plus 23. Temperature adds little this week. We show this on purpose, so a person can judge whether an alert makes sense.

## Slide 6: A person decides, everything is logged (about 60 s)
Now the human part. A High alert appears under "Needs your decision". The officer approves it, or rejects it with a written reason,
and a rejection is final for that hospital and week. The decision is recorded under the officer's login name. Approving doesn't
send anything. Releasing the message is a separate, deliberate step, and it is only possible after approval. Every action is
written to an audit log with the time and the name. Each entry is chained to the one before it, so if someone edited the history,
the integrity check would fail and decisions would be blocked. The tool runs only on the user's own computer, with hashed
passwords and login sessions, and these rules are enforced in the code and covered by automated tests, not just by how the screen looks.

## Slide 7: How well does it work? (about 85 s)
So, does it work? Compared with simply assuming "same as last week", the model's average error was 22.5 percent lower at the
Queen Elizabeth hospital and 16 percent lower at the Royal Infirmary.
To see whether weather really helps, we compared the model with weather against the same model without it. At the Queen
Elizabeth, weather gave a 12.9 percent improvement, and the statistical test says that is unlikely to be chance. At the Royal
Infirmary the result was inconclusive. Temperature carried most of the weather benefit, which is why the tool uses a
temperature-only model. We should be open that we chose that model after seeing the results.
We also tested with real archived weather forecasts instead of observed weather. Then the Royal Infirmary improvement falls to
13.2 percent, below the 15 percent target we set ourselves.
For alerts, at the two main hospitals roughly half to two-thirds of High alerts were right, and alerts caught about a third to a half
of the unusually busy weeks.

## Slide 8: Limits, stated plainly (about 50 s)
Here are the limits, stated plainly. Alerts miss some busy weeks, so no alert does not mean all is well. The link between
temperature and attendance is an association, not proof of cause, and illnesses such as flu are not in the model. We tested one
city over one period. The tool is a prototype that runs on one computer. It hasn't been tried by hospital staff, it isn't clinically
validated, and it isn't endorsed by Public Health Scotland or the NHS.

## Slide 9: Closing (about 40 s)
To sum up: open data in, a forecast out, a person decides. The project uses only published, aggregated data, with no patient
records, and the smallest weekly count is over 200, so nobody can be identified. The code has 97 automated tests for the tool
and 18 for the analysis, and every number in the results write-up is checked against the result files. Next come the final report
and the recorded presentation. The data credits are on screen: Public Health Scotland, under the Open Government Licence,
and Open-Meteo.
