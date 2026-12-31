# Puts the current weather into the window of assets/oda.svg.
import json
import re
import urllib.request

URL = ("https://api.open-meteo.com/v1/forecast?latitude=40.9&longitude=29.2"
       "&current=weather_code,is_day")
SVG = "assets/oda.svg"


def sky(code):
    if code <= 1:
        return "acik"      # clear
    if code == 2:
        return "parcali"   # partly cloudy
    if code == 3:
        return "bulutlu"   # cloudy
    if code in (45, 48):
        return "sis"       # fog
    if code >= 95:
        return "firtina"   # storm
    if code in (71, 73, 75, 77, 85, 86):
        return "kar"       # snow
    return "yagmur"        # rain


with urllib.request.urlopen(URL, timeout=30) as answer:
    now = json.load(answer)["current"]

state = ("gunduz " if now["is_day"] else "gece ") + sky(int(now["weather_code"]))

with open(SVG, encoding="utf-8", newline="") as f:
    old = f.read()
new, found = re.subn(r'class="(?:gunduz|gece) [a-z]+"', 'class="%s"' % state, old, count=1)
if not found:
    raise SystemExit("oda.svg changed: weather mark not found")
if new != old:
    with open(SVG, "w", encoding="utf-8", newline="") as f:
        f.write(new)
print(state)
