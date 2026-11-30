"""Render the demo-video slides (1920x1080 PNGs). Numbers come from analysis/RESULTS.md and the two dashboard screenshots."""
import os, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter

OUT = sys.argv[1]
IMG = sys.argv[2]
os.makedirs(OUT, exist_ok=True)
W, H = 1920, 1080

BG = (12, 18, 28); PANEL = (21, 31, 46); PANEL2 = (27, 40, 59); LINE = (45, 62, 86)
TEXT = (232, 238, 246); MUTED = (146, 162, 184)
BLUE = (96, 170, 255); ORANGE = (255, 140, 84); GREEN = (70, 208, 148)

UBUNTU = "/usr/share/fonts/truetype/ubuntu/Ubuntu[wdth,wght].ttf"
DEJAVU = "/usr/share/fonts/truetype/dejavu/DejaVuSans%s.ttf"


def font(size, bold=False):
    try:
        f = ImageFont.truetype(UBUNTU, size)
        f.set_variation_by_axes([100, 700 if bold else 400])
        return f
    except Exception:
        return ImageFont.truetype(DEJAVU % ("-Bold" if bold else ""), size)


def wrap(d, text, f, maxw):
    lines, cur = [], ""
    for w in text.split():
        t = (cur + " " + w).strip()
        if d.textlength(t, font=f) <= maxw:
            cur = t
        else:
            lines.append(cur); cur = w
    if cur:
        lines.append(cur)
    return lines


def para(d, x, y, text, f, fill, maxw, lh=None):
    lh = lh or int(f.size * 1.38)
    for ln in wrap(d, text, f, maxw):
        d.text((x, y), ln, font=f, fill=fill)
        y += lh
    return y


def canvas(n, total=9):
    im = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(im)
    d.rectangle([0, 0, W, 8], fill=BLUE)
    d.text((110, 1022), "A&E Pressure Early Warning  ·  student research prototype  ·  decision support, not clinical advice",
           font=font(21), fill=(110, 126, 148))
    d.text((W - 110, 1022), f"{n} / {total}", font=font(21), fill=(110, 126, 148), anchor="ra")
    return im, d


def heading(d, text, sub=None):
    d.text((110, 86), text, font=font(60, True), fill=TEXT)
    d.rectangle([110, 172, 190, 178], fill=BLUE)
    if sub:
        d.text((110, 198), sub, font=font(30), fill=MUTED)


def card(d, box, fill=PANEL, outline=LINE, r=22, width=2):
    d.rounded_rectangle(box, radius=r, fill=fill, outline=outline, width=width)


def paste_rounded(im, src, xy, r=16, border=LINE):
    mask = Image.new("L", src.size, 0)
    ImageDraw.Draw(mask).rounded_rectangle([0, 0, src.size[0], src.size[1]], radius=r, fill=255)
    sh = Image.new("RGBA", (src.size[0] + 60, src.size[1] + 60), (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle([30, 36, src.size[0] + 30, src.size[1] + 36], radius=r, fill=(0, 0, 0, 150))
    sh = sh.filter(ImageFilter.GaussianBlur(14))
    im.paste(sh, (xy[0] - 30, xy[1] - 30), sh)
    im.paste(src, xy, mask)
    ImageDraw.Draw(im).rounded_rectangle([xy[0], xy[1], xy[0] + src.size[0], xy[1] + src.size[1]], radius=r, outline=border, width=2)


def marker(d, cx, cy, n, color=ORANGE):
    d.ellipse([cx - 22, cy - 22, cx + 22, cy + 22], fill=color, outline=BG, width=3)
    d.text((cx, cy - 1), str(n), font=font(26, True), fill=(14, 18, 26), anchor="mm")


S8 = Image.open(os.path.join(IMG, "8.png")).convert("RGB")
S9 = Image.open(os.path.join(IMG, "9.png")).convert("RGB")


def crop_scale(src, box, k):
    c = src.crop(box)
    return c.resize((int(c.size[0] * k), int(c.size[1] * k)), Image.LANCZOS)


# ---------------------------------------------------------------- 1 title
im, d = canvas(1)
d.text((110, 300), "HONOURS PROJECT PROTOTYPE", font=font(30, True), fill=BLUE)
d.text((110, 360), "A&E Pressure", font=font(132, True), fill=TEXT)
d.text((110, 505), "Early Warning", font=font(132, True), fill=TEXT)
d.rectangle([110, 690, 260, 698], fill=ORANGE)
para(d, 110, 730, "Forecasting next week's A&E attendance at Glasgow hospitals from past attendance and weather, "
     "with a person who approves every alert.", font(40), MUTED, 1250, 56)
im.save(f"{OUT}/s1.png")

# ---------------------------------------------------------------- 2 what it does
im, d = canvas(2)
heading(d, "What it does", "From open data to a decision made by a person")
nodes = [
    ("1", "Open data", "Weekly A&E attendance (Public Health Scotland) plus daily weather and air quality (Open-Meteo)", BLUE),
    ("2", "Forecast", "A model predicts next week's attendance for each hospital", BLUE),
    ("3", "Risk label", "Low, Medium or High, compared with the last 52 weeks", BLUE),
    ("4", "A person decides", "Only High creates an alert. A named officer approves it, or rejects it with a reason", ORANGE),
    ("5", "Released", "The message goes out only after approval. Every step is logged", GREEN),
]
nw, gap, x0, y0, nh = 296, 60, 100, 300, 400
for i, (n, t, desc, col) in enumerate(nodes):
    x = x0 + i * (nw + gap)
    card(d, [x, y0, x + nw, y0 + nh], fill=PANEL, outline=col if col == ORANGE else LINE, width=3 if col == ORANGE else 2)
    d.ellipse([x + 24, y0 + 24, x + 76, y0 + 76], fill=col)
    d.text((x + 50, y0 + 49), n, font=font(30, True), fill=(14, 18, 26), anchor="mm")
    d.text((x + 24, y0 + 100), t, font=font(31, True), fill=TEXT)
    para(d, x + 24, y0 + 154, desc, font(26), MUTED, nw - 48, 36)
    if i < 4:
        ax = x + nw + 14
        d.polygon([(ax, y0 + nh // 2 - 18), (ax + 32, y0 + nh // 2), (ax, y0 + nh // 2 + 18)], fill=(90, 112, 142))
d.text((110, 760), "Three hospitals", font=font(28, True), fill=TEXT)
chips = ["QEUH · Queen Elizabeth University Hospital", "GRI · Glasgow Royal Infirmary", "RHC · Royal Hospital for Children"]
cx = 110
for c in chips:
    tw = d.textlength(c, font=font(27))
    card(d, [cx, 815, cx + tw + 50, 880], fill=PANEL2, r=32)
    d.text((cx + 25, 847), c, font=font(27), fill=TEXT, anchor="lm")
    cx += tw + 50 + 24
im.save(f"{OUT}/s2.png")

# ---------------------------------------------------------------- 3 data and model
im, d = canvas(3)
heading(d, "The data and the model", "Built to be explainable, and tested the way it would be used")
cards3 = [
    ("609", "weeks of data", "22 Feb 2015 to 18 Oct 2026. One attendance figure per hospital per week, plus daily weather and air quality.", BLUE),
    ("Explainable", "model", "Uses recent attendance, time of year, bank holidays and temperature. Each factor's push can be shown, which is how the tool says why.", GREEN),
    ("146", "test weeks", "Each week the model is re-fitted on earlier weeks only, then forecasts the next one (7 Jan 2024 to 18 Oct 2026).", ORANGE),
]
for i, (big, small, desc, col) in enumerate(cards3):
    x = 100 + i * 590
    card(d, [x, 290, x + 540, 860])
    d.rectangle([x, 290, x + 540, 300], fill=col)
    d.text((x + 36, 360), big, font=font(78 if len(big) < 6 else 62, True), fill=col)
    d.text((x + 36, 460), small, font=font(36, True), fill=TEXT)
    para(d, x + 36, 530, desc, font(29), MUTED, 470, 42)
im.save(f"{OUT}/s3.png")

# ---------------------------------------------------------------- 4 dashboard overview
im, d = canvas(4)
heading(d, "The dashboard", "One card per hospital, with a plain-language risk label")
k = 1.25
crop = (570, 140, 1430, 780)
ov = crop_scale(S8, crop, k)
ox, oy = 70, 250
paste_rounded(im, ov, (ox, oy))


def at(sx, sy):
    return (int(ox + (sx - crop[0]) * k), int(oy + (sy - crop[1]) * k))


for n, (sx, sy) in enumerate([(770, 236), (1143, 322), (1100, 470), (1143, 600)], 1):
    marker(d, *at(sx, sy), n)
items = [
    ("Summary strip", "How many hospitals are High, Medium or Low, and how many alerts are waiting."),
    ("Risk label and forecast", "The predicted number of patients for the week, and whether it is up or down on last week."),
    ("52-week chart", "The dot is the forecast. Shaded bands mark busy territory: above the 75th and 90th percentile."),
    ("What drives it", "Red pushes the forecast up, blue pushes it down. Patterns in past data, not proven causes."),
]
y = 270
for i, (t, desc) in enumerate(items, 1):
    marker(d, 1250, y + 22, i)
    d.text((1294, y), t, font=font(33, True), fill=TEXT)
    y = para(d, 1294, y + 46, desc, font(26), MUTED, 520, 36) + 34
im.save(f"{OUT}/s4.png")

# ---------------------------------------------------------------- 5 reading one card (GRI)
im, d = canvas(5)
gcrop = (865, 292, 1135, 748)
g = crop_scale(S8, gcrop, 2.0)
paste_rounded(im, g, (150, 78))
x = 850
d.text((x, 100), "Reading one card: GRI", font=font(56, True), fill=TEXT)
d.rectangle([x, 182, x + 80, 188], fill=BLUE)
d.text((x, 235), "1,827", font=font(110, True), fill=ORANGE)
d.text((x + 330, 290), "forecast, vs 1,828 last week (−0.1%)", font=font(30), fill=MUTED)
d.text((x, 410), "So why is it High?", font=font(38, True), fill=TEXT)
y = para(d, x, 465, "High compares the forecast with the last 52 weeks. It sits above the 90th-percentile band, so the week is "
         "unusually busy, even though it is flat on last week.", font(31), MUTED, 900, 44)
d.text((x, y + 40), "What pushes the forecast", font=font(38, True), fill=TEXT)
y = para(d, x, y + 95, "Attendance last week (+123), two weeks ago (+50) and time of year (+23) push it up. "
         "Temperature adds little this week.", font(31), MUTED, 900, 44)
card(d, [x, y + 45, x + 900, y + 125], fill=PANEL2, r=16)
d.text((x + 30, y + 85), "Patterns in past data, not proven causes.", font=font(29), fill=TEXT, anchor="lm")
im.save(f"{OUT}/s5.png")

# ---------------------------------------------------------------- 6 decision + log
im, d = canvas(6)
heading(d, "A person decides. Everything is logged.", "Approving does not send anything: release is a separate step")
bcrop = (575, 378, 1425, 662)
b = crop_scale(S9, bcrop, 1.9)
paste_rounded(im, b, ((W - b.size[0]) // 2, 266))
cols = [
    ("Named officer", "Each decision is recorded under the officer's login name. Here: approved by Amman."),
    ("Two deliberate steps", "Approve first, then press Release message. A rejection needs a written reason."),
    ("Tamper-evident log", "Each entry is chained to the one before. If history were edited, the check fails and decisions are blocked."),
]
for i, (t, desc) in enumerate(cols):
    x = 110 + i * 590
    d.rectangle([x, 835, x + 6, 975], fill=ORANGE if i == 1 else BLUE)
    d.text((x + 24, 833), t, font=font(32, True), fill=TEXT)
    para(d, x + 24, 880, desc, font(26), MUTED, 490, 35)
im.save(f"{OUT}/s6.png")

# ---------------------------------------------------------------- 7 results
im, d = canvas(7)
heading(d, "How well does it work?", "Tested over 146 weeks, using only information available at the time")
stats = [
    ("22.5%", "lower average error than 'same as last week' at QEUH", BLUE),
    ("16.0%", "lower average error than 'same as last week' at GRI", BLUE),
    ("1/3 to 1/2", "of unusually busy weeks are caught by an alert", ORANGE),
]
for i, (big, small, col) in enumerate(stats):
    x = 100 + i * 590
    card(d, [x, 275, x + 540, 575])
    d.rectangle([x, 275, x + 540, 285], fill=col)
    d.text((x + 36, 340), big, font=font(86 if len(big) < 8 else 70, True), fill=col)
    para(d, x + 36, 460, small, font(30), TEXT, 470, 42)
card(d, [100, 620, 1820, 940], fill=PANEL2)
rows = [
    ("Weather helps at QEUH", "A 12.9% improvement over the same model without weather, statistically significant. At GRI the weather benefit is inconclusive."),
    ("Real forecasts are harder", "With real weather forecasts instead of observed weather, GRI's gain over 'same as last week' falls to 13.2%, below our 15% target."),
]
y = 650
for t, desc in rows:
    d.text((140, y), t, font=font(32, True), fill=TEXT)
    y = para(d, 140, y + 46, desc, font(27), MUTED, 1620, 38) + 26
im.save(f"{OUT}/s7.png")

# ---------------------------------------------------------------- 8 limits
im, d = canvas(8)
heading(d, "Limits, stated plainly", "An alert is a prompt to check, not a guarantee")
lim = [
    ("Misses some busy weeks", "Alerts caught about a third to a half of unusually busy weeks in testing. No alert does not mean all is well."),
    ("Association, not cause", "Temperature is linked to attendance in past data. That does not prove it causes busier weeks."),
    ("A prototype", "Runs on one computer and has not been tried by hospital staff."),
    ("Not clinically validated", "Decision support only. Not endorsed by Public Health Scotland or the NHS."),
]
for i, (t, desc) in enumerate(lim):
    x = 110 + (i % 2) * 880
    y = 290 + (i // 2) * 320
    card(d, [x, y, x + 830, y + 280])
    d.ellipse([x + 30, y + 32, x + 82, y + 84], fill=ORANGE)
    d.text((x + 56, y + 58), str(i + 1), font=font(30, True), fill=(14, 18, 26), anchor="mm")
    d.text((x + 106, y + 40), t, font=font(36, True), fill=TEXT)
    para(d, x + 36, y + 112, desc, font(29), MUTED, 760, 42)
im.save(f"{OUT}/s8.png")

# ---------------------------------------------------------------- 9 close
im, d = canvas(9)
d.text((110, 270), "Open data in.", font=font(100, True), fill=TEXT)
d.text((110, 395), "A forecast out.", font=font(100, True), fill=BLUE)
d.text((110, 520), "A person decides.", font=font(100, True), fill=ORANGE)
para(d, 110, 700, "97 automated tests pass, and every number in the results write-up is checked against the result files.",
     font(32), MUTED, 1700, 46)
d.text((110, 810), "github.com/Stradok/glasgow-ae-early-warning", font=font(34, True), fill=TEXT)
para(d, 110, 900, "Contains public sector information licensed under the Open Government Licence v3.0. "
     "Weather data by Open-Meteo.com (CC BY 4.0). A student research prototype, not endorsed by Public Health Scotland or the NHS.",
     font(23), (120, 136, 158), 1650, 32)
im.save(f"{OUT}/s9.png")
print("ok")
