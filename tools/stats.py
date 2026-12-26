"""Live stats: fetches numbers from the GitHub GraphQL API and redraws
assets/stats.svg, assets/contrib.svg and assets/languages.svg.

Run by .github/workflows/stats.yml (needs GH_TOKEN). Locally:
    GH_TOKEN=<token> python tools/stats.py
"""
import json, os, sys, urllib.request
from datetime import date, datetime, timedelta
sys.path.insert(0, os.path.dirname(__file__))
from theme import *

USER_LOGIN = os.environ.get("GH_USER", USER)


def gql(query):
    req = urllib.request.Request("https://api.github.com/graphql", json.dumps({"query": query}).encode(),
                                 {"Authorization": "bearer " + os.environ["GH_TOKEN"], "User-Agent": "profile-stats"})
    out = json.load(urllib.request.urlopen(req, timeout=60))
    if "errors" in out:
        raise SystemExit(out["errors"])
    return out["data"]["user"]


CAL = "contributionCalendar{totalContributions weeks{contributionDays{date contributionCount}}}"


def fetch():
    u = gql('{user(login:"%s"){createdAt followers{totalCount} pullRequests{totalCount} issues{totalCount}'
            ' repositories(ownerAffiliations:OWNER,isFork:false,privacy:PUBLIC,first:100){totalCount nodes{stargazerCount'
            ' languages(first:8,orderBy:{field:SIZE,direction:DESC}){edges{size node{name color}}}}}'
            ' contributionsCollection{totalCommitContributions %s}}}' % (USER_LOGIN, CAL))
    first = int(u["createdAt"][:4])
    years = range(first, date.today().year + 1)
    q = "".join('y%d:contributionsCollection(from:"%d-01-01T00:00:00Z",to:"%d-12-31T23:59:59Z"){totalCommitContributions %s}'
                % (y, y, y, CAL) for y in years)
    h = gql('{user(login:"%s"){%s}}' % (USER_LOGIN, q))
    days, commits = {}, 0
    for y in years:
        c = h["y%d" % y]
        commits += c["totalCommitContributions"]
        for wk in c["contributionCalendar"]["weeks"]:
            for d in wk["contributionDays"]:
                days[d["date"]] = d["contributionCount"]
    langs = {}
    for r in u["repositories"]["nodes"]:
        for ed in r["languages"]["edges"]:
            n = ed["node"]
            langs.setdefault(n["name"], [0, n["color"] or "#8a97c2"])[0] += ed["size"]
    last = u["contributionsCollection"]
    return dict(
        commits_all=commits, commits_year=last["totalCommitContributions"], prs=u["pullRequests"]["totalCount"],
        issues=u["issues"]["totalCount"], repos=u["repositories"]["totalCount"], followers=u["followers"]["totalCount"],
        stars=sum(r["stargazerCount"] for r in u["repositories"]["nodes"]), days=days,
        total_year=last["contributionCalendar"]["totalContributions"],
        weeks=[[d for d in wk["contributionDays"]] for wk in last["contributionCalendar"]["weeks"]],
        langs=sorted(([k, v[0], v[1]] for k, v in langs.items()), key=lambda x: -x[1]), today=date.today().isoformat())


def streaks(days):
    ds = sorted(days)
    best = run = 0
    prev = None
    for d in ds:
        if days[d] > 0:
            run = run + 1 if prev and (date.fromisoformat(d) - prev).days == 1 else 1
            best = max(best, run)
            prev = date.fromisoformat(d)
        else:
            run, prev = 0, None
    cur, d = 0, date.today()
    if days.get(d.isoformat(), 0) == 0:
        d -= timedelta(days=1)  # today may not have a commit yet
    while days.get(d.isoformat(), 0) > 0:
        cur += 1
        d -= timedelta(days=1)
    return cur, best, sum(1 for v in days.values() if v)


def n(v):
    return "–" if v is None else f"{v:,}"


def stats_svg(d):
    cur, best, active = streaks(d["days"])
    tiles = [("commit", d["commits_all"], "commits, all time", C["cy"]), ("calendar", d["commits_year"], "commits, last 12 months", C["vi"]),
             ("pr", d["prs"], "pull requests", C["gr"]), ("repo", d["repos"], "public repositories", C["og"]),
             ("star", d["stars"], "stars earned", C["am"]), ("users", d["followers"], "followers", C["pk"]),
             ("bolt", cur, "day streak, current", C["bl"]), ("award", best, "day streak, longest", C["cy"])]
    body = panel(900, 316) + text(36, 40, "// live from github", 13, C["cy"], 600, True)
    body += text(864, 40, d["today"] if d["today"].startswith("seed") else "updated " + d["today"], 12, C["dim"], 400, True, "end")
    for i, (g, v, lab, col) in enumerate(tiles):
        x, y = 36 + (i % 4) * 210, 62 + (i // 4) * 108
        body += (f'<g><rect x="{x}" y="{y}" width="198" height="96" rx="12" fill="{C["panel2"]}" stroke="{C["edge"]}"/>'
                 f'<rect x="{x}" y="{y+14}" width="4" height="68" rx="2" fill="{col}"/>'
                 + glyph(g, x + 160, y + 16, 22, col)
                 + text(x + 20, y + 54, n(v), 36, C["ink"], 800)
                 + text(x + 20, y + 76, lab, 12, C["mut"], 400, True)
                 + f'<rect x="{x+20}" y="{y+85}" width="0" height="3" rx="1.5" fill="{col}"><animate attributeName="width" from="0" '
                   f'to="64" dur="1.2s" begin="{i*0.12:.2f}s" fill="freeze"/></rect></g>')
    body += text(36, 300, f"{n(active)} active days. Commit counts include default-branch commits only. Source: GitHub GraphQL API.", 11, C["dim"], 400, True)
    return svg(900, 316, body, f"GitHub stats: {n(d['commits_all'])} commits, {n(d['prs'])} pull requests, {n(d['repos'])} repositories, "
               f"{n(d['stars'])} stars, {n(d['followers'])} followers, current streak {cur} days, longest streak {best} days")


LEVELS = ["#1d2650", "#3a2f94", "#6d5ae6", "#22d3ee", "#34d399"]


def contrib_svg(d):
    weeks = d["weeks"]
    mx = max([x["contributionCount"] for wk in weeks for x in wk] + [1])
    css = ".c{opacity:0;animation:f .45s ease-out forwards}@keyframes f{from{opacity:0;transform:scale(.4)}to{opacity:1;transform:scale(1)}}.c{transform-box:fill-box;transform-origin:center}"
    body = panel(900, 214) + text(36, 40, "// contribution map", 13, C["vi"], 600, True)
    body += text(864, 40, f"{n(d['total_year'])} contributions in the last year", 12, C["mut"], 400, True, "end")
    x0, y0, s, g = 62, 62, 12, 3
    last_month = None
    for i, wk in enumerate(weeks):
        for dd in wk:
            dt = date.fromisoformat(dd["date"])
            if dt.day <= 7 and dt.weekday() == 0 and dt.month != last_month and i < len(weeks) - 2:
                body += text(x0 + i * (s + g), y0 - 6, dt.strftime("%b"), 10, C["dim"], 400, True)
                last_month = dt.month
            cnt = dd["contributionCount"]
            lvl = 0 if cnt == 0 else min(4, 1 + int(3.999 * cnt / mx))
            wd = (dt.weekday() + 1) % 7  # Sunday first, like GitHub
            body += (f'<rect class="c" x="{x0 + i*(s+g)}" y="{y0 + wd*(s+g)}" width="{s}" height="{s}" rx="3" fill="{LEVELS[lvl]}" '
                     f'style="animation-delay:{i*0.025:.2f}s"><title>{dt.isoformat()}: {cnt}</title></rect>')
    for r, lab in ((1, "Mon"), (3, "Wed"), (5, "Fri")):
        body += text(36, y0 + r * (s + g) + 10, lab, 10, C["dim"], 400, True)
    lx = 640
    body += text(lx - 8, 196, "less", 10, C["dim"], 400, True, "end")
    for k, col in enumerate(LEVELS):
        body += f'<rect x="{lx + k*17}" y="187" width="12" height="12" rx="3" fill="{col}"/>'
    body += text(lx + 5 * 17 + 4, 196, "more", 10, C["dim"], 400, True)
    return svg(900, 214, body, f"Contribution map: {n(d['total_year'])} contributions in the last year", css)


def languages_svg(d):
    langs = d["langs"][:6]
    other = sum(x[1] for x in d["langs"][6:])
    tot = sum(x[1] for x in d["langs"]) or 1
    rows = langs + ([["Other", other, C["dim"]]] if other else [])
    body = panel(900, 150) + text(36, 40, "// languages across my public repositories", 13, C["gr"], 600, True)
    x, wtot = 36, 828
    for i, (name, size, col) in enumerate(rows):
        w = max(3, wtot * size / tot)
        body += (f'<rect x="{x:.1f}" y="58" width="0" height="16" fill="{col}"><animate attributeName="width" from="0" to="{w - 2:.1f}" '
                 f'dur="1s" begin="{i*0.1:.1f}s" fill="freeze"/></rect>')
        x += w
    body += '<rect x="36" y="58" width="828" height="16" rx="8" fill="none" stroke="#111830" stroke-width="6"/>'
    for i, (name, size, col) in enumerate(rows):
        cx, cy = 36 + (i % 4) * 210, 100 + (i // 4) * 28
        body += (f'<circle cx="{cx+6}" cy="{cy}" r="6" fill="{col}"/>' + text(cx + 20, cy + 4, f"{name}", 13, C["ink"], 600)
                 + text(cx + 20 + len(name) * 7.6 + 8, cy + 4, f"{100*size/tot:.1f}%", 12, C["mut"], 400, True))
    return svg(900, 150, body, "Languages: " + ", ".join(f"{r[0]} {100*r[1]/tot:.0f}%" for r in rows))


def render(d, out=None):
    out = out or ROOT / "assets"
    (out / "stats.svg").write_text(stats_svg(d), encoding="utf-8")
    (out / "contrib.svg").write_text(contrib_svg(d), encoding="utf-8")
    (out / "languages.svg").write_text(languages_svg(d), encoding="utf-8")


if __name__ == "__main__":
    render(fetch())
    print("stats refreshed")
