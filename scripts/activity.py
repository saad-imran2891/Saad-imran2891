"""Draws the activity panel from real GitHub data. Without GITHUB_TOKEN it writes a labelled placeholder."""
import json, os, urllib.request
from theme import *

USER = os.environ.get("USERNAME_GH", "saad-imran2891")
Q = """query($u:String!){user(login:$u){
 repositories(ownerAffiliations:OWNER,privacy:PUBLIC,isFork:false,first:100){totalCount nodes{stargazerCount}}
 followers{totalCount}
 contributionsCollection{contributionCalendar{totalContributions weeks{contributionDays{contributionCount date}}}}}}"""

def fetch():
    req = urllib.request.Request("https://api.github.com/graphql", json.dumps({"query": Q, "variables": {"u": USER}}).encode(),
                                 {"Authorization": "bearer " + os.environ["GITHUB_TOKEN"]})
    data = json.load(urllib.request.urlopen(req, timeout=30))
    if data.get("errors"): raise SystemExit(data["errors"])
    return data["data"]["user"]

def draw(u):
    head = t(20, 30, "05 / ACTIVITY TELEMETRY", 15, CYAN, extra="letter-spacing='2'")
    if u is None:
        b = head + t(300, 140, "PLACEHOLDER: no data yet", 20, VIOLET, extra="text-anchor='middle'")
        b += t(300, 170, "Run the “Update telemetry” action once.", 15, DIM, extra="text-anchor='middle'")
        return save("animations/activity.svg", 270, b, "", "Activity placeholder")
    cal = u["contributionsCollection"]["contributionCalendar"]
    days = [d for w in cal["weeks"] for d in w["contributionDays"]]
    weekly = [sum(d["contributionCount"] for d in w["contributionDays"]) for w in cal["weeks"]]
    top = max(weekly) or 1
    b = head + t(580, 30, "to " + days[-1]["date"], 13, DIM, extra="text-anchor='end'")
    stats = [("CONTRIBUTIONS", cal["totalContributions"]), ("ACTIVE DAYS", sum(d["contributionCount"] > 0 for d in days)),
             ("PUBLIC REPOS", u["repositories"]["totalCount"]), ("STARS", sum(n["stargazerCount"] for n in u["repositories"]["nodes"]))]
    for i, (k, v) in enumerate(stats):
        x = 20 + i*142
        b += f"<rect x='{x}' y='46' width='134' height='66' rx='8' fill='{PANEL}' stroke='{LINE}'/>"
        b += t(x+12, 78, str(v), 26, TEXT, extra="font-weight='700'") + t(x+12, 100, k, 11, DIM)
    step = 560 / len(weekly)
    for i, v in enumerate(weekly):
        h = 2 if v == 0 else 8 + 92 * v / top
        b += f"<rect class='bar' x='{20+i*step:.1f}' y='{232-h:.1f}' width='{step-3:.1f}' height='{h:.1f}' fill='{CYAN if v else LINE}' style='animation-delay:{i*.025:.2f}s'/>"
    b += t(20, 254, "contributions per week, last 12 months", 12, DIM)
    css = ".bar{transform-box:fill-box;transform-origin:bottom;animation:g .8s ease both}@keyframes g{from{transform:scaleY(0)}}"
    save("animations/activity.svg", 270, b, css, f"{cal['totalContributions']} GitHub contributions in the last year")

draw(fetch() if os.environ.get("GITHUB_TOKEN") else None)
