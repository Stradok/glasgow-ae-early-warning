# Demo and recording scripts

Three scripts for showing the prototype, kept as written on 22 November 2026. Start the offline demo with `make demo`, open
http://localhost:8000 and sign in. The numbers are for the demo week ending 18 October 2026.
Put the lines in your own words, and check the module's AI rules before using any of them in assessed work.

## A. Demo walk-through (what to click and what to say)
Plain wording, so you can say it in your own words. Each step has **Do** (what to click) and **Say** (what to explain).

### Before you start
- Browser open at http://localhost:8000, signed in with your officer account.
- A terminal window open in the project folder, for step 7.

### 1. The empty dashboard (10 s)
**Do:** Show the top bar: DEMO MODE, Take the tour, your name, Sign out. Scroll slowly down to the bottom, then back up.
**Say:** "This is the dashboard. It's empty because I haven't asked for a forecast yet. It's in demo mode, so it replays a past week and keeps its own separate records."

### 2. Run the forecast (20 s)
**Do:** Click the blue **Run the demo forecast** button, top right.
**Say:** "I press this button and the tool predicts next week's A&E visits for three Glasgow hospitals. Each hospital gets its own card."

### 3. The summary strip (10 s)
**Do:** Point at the four boxes at the top: 1 high, 0 medium, 2 low, 1 alert waiting.
**Say:** "This is the quick answer. One hospital is flagged as unusually busy, two are normal, and one alert is waiting for a person to decide."

### 4. The three cards (about 1 minute)
**Do:** Go through them left to right. For each card, point at the label, the big number, the chart, then the bars.

**Say, for any card:**
- "The coloured label says how busy: Low means normal, High means unusually busy."
- "The big number is the predicted number of patients for the week, and the arrow shows whether that's up or down from last week."
- "The chart shows the last 52 weeks. The dot is this week's prediction. The shaded bands mark busy territory: above the upper band means busier than about 9 out of 10 recent weeks."
- "The bars show what's pushing the prediction. Red pushes it up and blue pushes it down."

**Then, for each hospital:**
- **QEUH:** "Normal range. About 1,953, slightly up on last week."
- **GRI, the important one:** "This one is High, about 1,827. Notice it's almost the same as last week. It's flagged because last week was already unusually busy, so it's high compared with a normal week, not because it jumped."
- **RHC:** "Normal range. About 1,442, slightly down."

**Say once, about the bars:** "In all three, the biggest push is how busy the last couple of weeks were. Weather, like temperature, is a small push. And these are patterns in past data, not proof of what causes busy weeks."

### 5. The decision (about 1 minute)
**Do:** Scroll down to **Needs your decision**.
**Say:** "Only a High forecast creates an alert, and the alert just sits here. Nothing is sent out automatically. A named person has to decide."

**Do:** Click **Approve**.
**Say:** "I approve it, and my name from the login is recorded. If I disagreed, I'd press Reject and have to type a reason. A rejection can't be undone for that hospital and week."

**Do:** Show the alert moving down to **Decided alerts**, then click **Release message**.
**Say:** "Approving doesn't send anything yet. This second button publishes the message. That's two deliberate steps."

### 6. The record of what happened (30 s)
**Do:** Scroll to **Audit log**. Point at the entries, then the green line.
**Say:** "Every action is written here with who did it and when: created, approved, released. Each entry is linked to the one before, so if anyone edited the history, the check at the top would fail and decisions would be blocked. Right now it says passed."

*Note: the "created" time will show earlier than "approved" and "released", because I ran the forecast once before recording. If you want to mention it, say "this was created earlier today in a test run".*

### 7. The released message (20 s)
**Do:** Open the folder `prototype/output/released_demo/` in the file manager, or run `ls prototype/output/released_demo` in the terminal. Open the one text file.
**Say:** "This is the message that was released, and it only exists because I approved it."

### 8. Optional: the same thing from the command line (30 s)
**Do:** In the terminal, in the `prototype/` folder: `python alert_tool.py --demo log`
**Say:** "Everything the web page does also works from the command line, and this shows the same record."

### 9. Finish on the limits (15 s)
**Do:** Scroll to the bottom to the **Know the limits** box.
**Say:** "To be clear about limits: in testing, the alerts caught about a third to a half of the busy weeks. So an alert is a prompt to check, and no alert doesn't mean everything is fine. It's a student prototype. It hasn't been tested by hospital staff and it's not clinically validated."

**Closing line:** "That's the tool: a forecast, a clear explanation, and a person who makes the decision."

### Quick tips
- Pause a second after each click so the screen settles before you talk.
- If you stumble, pause, then repeat the sentence. You can cut it out later.
- To reset the demo before another take: stop the server, move `prototype/output/alert_log_demo.jsonl`, `latest_forecast_demo.json` and `released_demo/` to a backup folder, then start it again. The alert ID and times will differ from the examples here.

## B. Spoken lines for the 8-step guided tour
**Screen action:** sign in, and the tour opens by itself. Wait about a second before you speak.

**Welcome**
> "When I sign in, a short guided tour starts automatically. It's there so a new officer knows what everything is without a manual. This tool forecasts next week's A&E attendance at three Glasgow hospitals and flags weeks that may be unusually busy. It supports a decision, it doesn't make one. Nothing goes out until a named person approves it."

*Click Next.*

**1. Get a forecast** (spotlight on the Run button)
> "Step one is this button. It computes next week's forecast. In real mode you can tick 'pull the latest data first', which downloads new attendance and weather figures. Today I'm in demo mode, which replays a past week offline, so you'll see the same result every time."

*Click Next.*

**2. One card per hospital** (spotlight on the cards)
> "Each hospital gets its own card. The coloured label is the risk class: Low, Medium or High. The big number is the forecast attendance for the week, and the arrow shows whether that's up or down on last week."

*Click Next.*

**3. How unusual is it?** (spotlight on the chart)
> "To judge whether a number is unusual, the chart shows the last 52 weeks as a line, and the dot is the forecast. The shaded bands mark the 75th and 90th percentile of those weeks. Above the 75th is Medium, above the 90th is High. So the risk label is relative to what's normal for that hospital."

*Click Next.*

**4. Why this forecast?** (spotlight on the drivers)
> "This answers the question 'why?'. The bars show what pushes the forecast above or below a typical week: recent attendance, time of year, bank holidays and temperature. One important caveat: these are patterns in past data. They are not proven causes."

*Click Next.*

**5. Your decision** (spotlight on the alerts panel)
> "This is where the human comes in. Only a High forecast creates an alert. Medium is watch-only. The officer can approve it, or reject it with a written reason, and a rejection is final for that hospital and week. The name on the decision comes from the login, so it can't be typed in by someone else. After approving, a Release button publishes the message."

*Click Next.*

**6. Everything is logged** (spotlight on the audit log)
> "Every action is written to a log with the officer's name and the time. Each entry is chained to the one before, so editing history is visible. If the integrity check ever fails, decisions are blocked until someone investigates."

*Click Next.*

**Know the limits** (spotlight on the footer)
> "Finally, the limits. In testing, the alerts caught about a third to a half of the high-pressure weeks. So treat an alert as a prompt to check, and no alert is not a guarantee. It hasn't been clinically validated. I can replay this tour any time from the Take the tour button in the top bar."

*Click Finish.*

**Transition into the live demo:**
> "That's the tour. Now I'll run a forecast and take an alert through the full workflow."

**Tips for the recording**
- Pause 1–2 seconds after each Next click, so the spotlight settles before you talk.
- If you stumble, stay in the same step and re-say that line. You can cut it in editing.
- Esc skips the tour, so don't press it by accident.
- In step 5, read the same wording the tool uses (Approve, Reject, Release) so the video matches the screen.
- Say "about a third to a half" exactly as written, and don't round it up.

## C. Talking points for the dashboard cards
### 1. Start with the summary strip (10 s)
- "One high, zero medium, two low, and one alert waiting for a decision."
- This is the quick answer. **Review now** jumps to the alert.
- Point at the header: forecast for the week ending 18 October 2026, "decision support only: predictive, not causal".

### 2. How to read any card (say it once, 15 s)
- Each card has the same four parts:
  - the **risk label**
  - the **forecast number** with the change from last week
  - the **52-week chart**
  - the **drivers**
- Drivers are measured in attendances above or below a typical week. **Red pushes the forecast up, blue pushes it down.**

### 3. QEUH: Low (~15 s)
- Forecast **1,953**, up 26 (+1.3%) on last week's 1,927. "Within the normal range."
- The chart dot sits inside the normal band.
- Drivers: the two previous weeks' attendance (+56, +54) and time of year (+16). Temperature is small (−7, −6).

### 4. GRI: High, the one to spend time on (~30 s)
- Forecast **1,827**, "unusually busy: needs an officer's decision".
- **Point out the surprise:** it's down 1 (−0.1%) on last week (1,828), yet it's High.
- Why: **High isn't about change, it's about level.** The dot sits above the 90th-percentile band of the last 52 weeks. Last week was already very busy.
- Drivers: last week's attendance is the biggest (+123), then two weeks ago (+50) and time of year (+23). Temperature is small (+7, −8).
- Point at the bottom of the card: **Alert <id>: pending**. A person must decide.

### 5. RHC: Low (~10 s)
- Forecast **1,442**, down 11 (−0.7%) on last week's 1,453. "Within the normal range."
- Drivers: mostly last week's attendance (+147). No alert, so nothing to decide.

### Points to make
- **Recent attendance is the main driver in every card.** Weather is a small contribution here. Say that honestly: it's the right message, and it matches the study, where temperature adds a modest gain over the baseline and is an association, not a cause.
- **Don't say the model predicted a surge.** GRI is high because it's already high.
- **Don't call the forecast "correct".** This is a past week replayed as if it were the future.
