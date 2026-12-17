"""Build the animated SVG cards shown on the profile README.

Runs in GitHub Actions (see .github/workflows/profile-cards.yml) once a day.
Reads public data only, through the GraphQL API, with GITHUB_TOKEN.
Python standard library only.
"""

import json
import re
import os
import sys
import urllib.request
from collections import defaultdict
from datetime import datetime, timezone
from html import escape
from pathlib import Path

USER = os.environ.get("PROFILE_USER", "SmurfCat1234")
OUT = Path(__file__).resolve().parent.parent / "assets"

# Palette: dark card, chartreuse accent (close to the chartreuse-dark theme).
BG = "#0d1117"
PANEL = "#111a0f"
BORDER = "#3d4a2c"
ACCENT = "#b6f23a"
ACCENT_2 = "#6fd3a8"
TEXT = "#e6edf3"
MUTED = "#8b949e"
MONO = "ui-monospace,SFMono-Regular,Consolas,Menlo,monospace"
SANS = "-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif"


def graphql(query, variables=None):
    token = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
    if not token:
        sys.exit("GITHUB_TOKEN is not set")
    body = json.dumps({"query": query, "variables": variables or {}}).encode()
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        data=body,
        headers={"Authorization": f"bearer {token}", "User-Agent": "profile-cards"},
    )
    with urllib.request.urlopen(req, timeout=30) as resp:
        data = json.load(resp)
    if data.get("errors"):
        sys.exit(f"GraphQL error: {data['errors']}")
    return data["data"]


def search_count(q):
    d = graphql("query($q:String!){search(query:$q,type:ISSUE){issueCount}}", {"q": q})
    return d["search"]["issueCount"]


def upstream_prs():
    """PRs by USER in repositories the user does not own, grouped by repo."""
    per_repo = defaultdict(lambda: {"merged": 0, "open": 0, "closed": 0, "stars": 0})
    prs = []
    cursor = None
    q = f"author:{USER} is:pr -user:{USER}"
    while True:
        d = graphql(
            """query($q:String!,$after:String){search(query:$q,type:ISSUE,first:100,after:$after){
                 pageInfo{hasNextPage endCursor}
                 nodes{... on PullRequest{state title url createdAt mergedAt additions deletions repository{nameWithOwner stargazerCount}}}}}""",
            {"q": q, "after": cursor},
        )
        s = d["search"]
        for n in s["nodes"]:
            if not n:
                continue
            r = per_repo[n["repository"]["nameWithOwner"]]
            r[n["state"].lower()] += 1
            r["stars"] = n["repository"]["stargazerCount"]
            prs.append(n)
        if not s["pageInfo"]["hasNextPage"]:
            return per_repo, prs
        cursor = s["pageInfo"]["endCursor"]


def collect():
    d = graphql(
        """query($u:String!){user(login:$u){
             contributionsCollection{totalCommitContributions totalPullRequestContributions
               totalIssueContributions totalPullRequestReviewContributions
               contributionCalendar{totalContributions}}
             repositoriesContributedTo(contributionTypes:[PULL_REQUEST,COMMIT]){totalCount}}}""",
        {"u": USER},
    )["user"]
    c = d["contributionsCollection"]
    repos, prs = upstream_prs()
    return {
        "prs": search_count(f"author:{USER} is:pr"),
        "merged_upstream": sum(r["merged"] for r in repos.values()),
        "in_review": sum(r["open"] for r in repos.values()),
        "issues": search_count(f"author:{USER} is:issue"),
        "commits_year": c["totalCommitContributions"],
        "contrib_year": c["contributionCalendar"]["totalContributions"],
        "reviews_year": c["totalPullRequestReviewContributions"],
        "repos_contributed": d["repositoriesContributedTo"]["totalCount"],
        "repos": repos,
        "pr_list": prs,
    }


# ---------------------------------------------------------------- SVG helpers

def card(width, height, title, body, extra_css=""):
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img" aria-label="{escape(title)}">
<style>
  .t {{ font: 600 17px {SANS}; fill: {ACCENT}; }}
  .tag {{ font: 500 10px {MONO}; fill: {MUTED}; letter-spacing: 1px; }}
  .lbl {{ font: 400 13.5px {SANS}; fill: {TEXT}; }}
  .num {{ font: 700 14px {MONO}; fill: {ACCENT}; }}
  .sub {{ font: 400 11px {SANS}; fill: {MUTED}; }}
  .row {{ opacity: 0; animation: rise .6s ease-out forwards; }}
  @keyframes rise {{ from {{ opacity: 0; transform: translateY(6px); }} to {{ opacity: 1; transform: none; }} }}
  @media (prefers-reduced-motion: reduce) {{ .row, .bar {{ animation: none; opacity: 1; transform: none; }} }}
{extra_css}
</style>
<rect x="0.5" y="0.5" width="{width - 1}" height="{height - 1}" rx="10" fill="{PANEL}" stroke="{BORDER}"/>
<text x="22" y="36" class="t">{escape(title)}</text>
<text x="{width - 22}" y="35" class="tag" text-anchor="end">LIVE · DAILY</text>
{body}
</svg>
"""


ICONS = {
    # 14x14 glyphs drawn with strokes so they stay crisp at any size.
    "merge": '<circle cx="3" cy="3" r="2"/><circle cx="3" cy="12" r="2"/><circle cx="11" cy="8" r="2"/><path d="M3 5v5M3 5c0 3 3 3 6 3"/>',
    "pr": '<circle cx="3" cy="3" r="2"/><circle cx="3" cy="12" r="2"/><circle cx="11" cy="12" r="2"/><path d="M3 5v5M11 10V6c0-2-1-3-3-3H6"/>',
    "eye": '<path d="M1 7c2-3.5 4-5 6-5s4 1.5 6 5c-2 3.5-4 5-6 5S3 10.5 1 7z"/><circle cx="7" cy="7" r="2"/>',
    "issue": '<circle cx="7" cy="7" r="5.5"/><circle cx="7" cy="7" r="1" fill="currentColor"/>',
    "commit": '<circle cx="7" cy="7" r="2.5"/><path d="M0 7h4.5M9.5 7H14"/>',
    "repo": '<path d="M3 1.5h8v11H4.5A1.5 1.5 0 0 1 3 11V1.5zM3 11a1.5 1.5 0 0 1 1.5-1.5H11"/>',
}


def icon(name, x, y):
    return (
        f'<g transform="translate({x},{y})" fill="none" stroke="{ACCENT}" stroke-width="1.4" '
        f'stroke-linecap="round" stroke-linejoin="round" color="{ACCENT}">{ICONS[name]}</g>'
    )


def activity_card(s):
    rows = [
        ("merge", "PRs merged upstream", s["merged_upstream"]),
        ("eye", "PRs in upstream review", s["in_review"]),
        ("pr", "Pull requests opened (all)", s["prs"]),
        ("issue", "Issues opened", s["issues"]),
        ("commit", "Contributions, last 12 months", s["contrib_year"]),
        ("repo", "Repositories contributed to", s["repos_contributed"]),
    ]
    body = []
    for i, (ic, label, val) in enumerate(rows):
        y = 66 + i * 27
        body.append(
            f'<g class="row" style="animation-delay:{0.15 + i * 0.12:.2f}s">'
            f'{icon(ic, 22, y - 11)}'
            f'<text x="46" y="{y}" class="lbl">{escape(label)}</text>'
            f'<text x="418" y="{y}" class="num" text-anchor="end">{val:,}</text></g>'
        )
    stamp = datetime.now(timezone.utc).strftime("%Y-%m-%d")
    body.append(f'<text x="22" y="{66 + len(rows) * 27 + 4}" class="sub">public data · updated {stamp}</text>')
    return card(440, 248, "Open-source activity", "\n".join(body))


def repos_card(s):
    items = sorted(((k, v) for k, v in s["repos"].items() if shown(k)), key=lambda kv: -(kv[1]['merged'] + kv[1]['open'] + kv[1]['closed']))[:4]
    top = max((v['merged'] + v['open'] + v['closed'] for _, v in items), default=1)
    bar_w = 396
    css = """  .bar { transform-box: fill-box; transform-origin: left; transform: scaleX(0);
          animation: grow 1s cubic-bezier(.2,.8,.2,1) forwards; }
  @keyframes grow { to { transform: scaleX(1); } }"""
    body = []
    for i, (repo, st) in enumerate(items):
        y = 66 + i * 40
        total = st['merged'] + st['open'] + st['closed']
        delay = 0.2 + i * 0.12
        x = 22
        segs = []
        for key, color in (("merged", ACCENT), ("open", ACCENT_2), ("closed", "#4b5563")):
            if st[key]:
                w = max(3, bar_w * st[key] / top)
                segs.append(f'<rect x="{x:.1f}" y="{y + 7}" width="{w:.1f}" height="7" rx="3.5" fill="{color}"/>')
                x += w + 2
        parts = [f"{st['merged']} merged"] if st["merged"] else []
        if st["open"]:
            parts.append(f"{st['open']} open")
        body.append(
            f'<g class="row" style="animation-delay:{delay:.2f}s">'
            f'<text x="22" y="{y}" class="lbl">{escape(repo)}</text>'
            f'<text x="418" y="{y}" class="sub" text-anchor="end">{" · ".join(parts) or f"{total} PRs"}</text></g>'
            f'<rect x="22" y="{y + 7}" width="{bar_w}" height="7" rx="3.5" fill="#1c2616"/>'
            f'<g class="bar" style="animation-delay:{delay + 0.1:.2f}s">{"".join(segs)}</g>'
        )
    ly = 66 + len(items) * 40 + 4
    legend = (
        f'<g class="row" style="animation-delay:.9s">'
        f'<circle cx="26" cy="{ly - 4}" r="4" fill="{ACCENT}"/><text x="35" y="{ly}" class="sub">merged</text>'
        f'<circle cx="92" cy="{ly - 4}" r="4" fill="{ACCENT_2}"/><text x="101" y="{ly}" class="sub">open</text>'
        f'<circle cx="146" cy="{ly - 4}" r="4" fill="#4b5563"/><text x="155" y="{ly}" class="sub">closed</text></g>'
    )
    body.append(legend)
    return card(440, 248, "Where my PRs go", "\n".join(body), css)


def header():
    lines = [
        "Rust · wgpu · Vulkan rendering",
        "iOS, macOS and Android app development",
        "Faster loading and a smoother UI",
        "LifeOS: Rust core, egui and Tauri front ends",
        "Self-hosted AI agents and automation",
    ]
    char_w, period = 10.2, 4.0
    total = period * len(lines)
    css, texts = [], []
    for i, line in enumerate(lines):
        n = len(line)
        w = n * char_w
        a = i * period / total * 100
        b = (i * period + 1.6) / total * 100  # typed
        c = ((i + 1) * period - 0.5) / total * 100  # hold, then erase
        d = ((i + 1) * period - 0.05) / total * 100
        css.append(
            f"  .l{i} {{ animation: k{i} {total}s steps(1) infinite; }}\n"
            f"  .c{i} {{ animation: w{i} {total}s infinite; }}\n"
            f"  @keyframes k{i} {{ 0% {{ opacity: 0 }} {a:.2f}% {{ opacity: 1 }} {d:.2f}% {{ opacity: 0 }} }}\n"
            f"  @keyframes w{i} {{ 0%, {a:.2f}% {{ width: 0; animation-timing-function: steps({n}, end) }}"
            f" {b:.2f}%, {c:.2f}% {{ width: {w:.1f}px; animation-timing-function: ease-in }}"
            f" {d:.2f}%, 100% {{ width: 0 }} }}"
        )
        texts.append(
            f'<g class="l{i}"><clipPath id="cp{i}"><rect class="c{i}" x="0" y="-20" height="30" width="0"/></clipPath>'
            f'<text clip-path="url(#cp{i})" class="type" textLength="{w:.1f}" lengthAdjust="spacing">{escape(line)}</text></g>'
        )
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="900" height="190" viewBox="0 0 900 190" role="img" aria-label="{USER}: {escape(' / '.join(lines))}">
<defs>
  <linearGradient id="g" x1="0" x2="1"><stop offset="0" stop-color="{ACCENT}"/><stop offset="1" stop-color="{ACCENT_2}"/></linearGradient>
  <pattern id="grid" width="24" height="24" patternUnits="userSpaceOnUse"><path d="M24 0H0v24" fill="none" stroke="#1b2418" stroke-width="1"/></pattern>
  <radialGradient id="glow" cx="0.15" cy="0.2" r="0.7"><stop offset="0" stop-color="{ACCENT}" stop-opacity=".16"/><stop offset="1" stop-color="{ACCENT}" stop-opacity="0"/></radialGradient>
</defs>
<style>
  .name {{ font: 700 44px {SANS}; fill: url(#g); }}
  .type {{ font: 500 17px {MONO}; fill: {TEXT}; }}
  .prompt {{ font: 700 17px {MONO}; fill: {ACCENT}; }}
  .tag {{ font: 600 12px {MONO}; fill: {MUTED}; letter-spacing: 2px; }}
  .scan {{ animation: scan 6s linear infinite; }}
  @keyframes blink {{ 50% {{ opacity: 0 }} }}
  @keyframes scan {{ from {{ transform: translateX(-200px) }} to {{ transform: translateX(1100px) }} }}
{chr(10).join(css)}
  @media (prefers-reduced-motion: reduce) {{ * {{ animation: none !important; }} .l0 {{ opacity: 1 }} .c0 {{ width: 900px }} }}
</style>
<rect width="900" height="190" rx="12" fill="{BG}"/>
<rect width="900" height="190" rx="12" fill="url(#grid)"/>
<rect width="900" height="190" rx="12" fill="url(#glow)"/>
<rect class="scan" x="0" y="0" width="160" height="2" fill="url(#g)" opacity=".7"/>
<rect x="0.5" y="0.5" width="899" height="189" rx="12" fill="none" stroke="{BORDER}"/>
<text x="44" y="82" class="name">{USER}</text>
<text x="46" y="110" class="tag">SOFTWARE ENGINEER · RENDERING · PERFORMANCE · AI TOOLING</text>
<g transform="translate(44,148)">
  <text x="0" y="0" class="prompt">&gt;</text>
  <g transform="translate(22,0)">
{chr(10).join(texts)}
  </g>
</g>
<g transform="translate(760,40)" fill="none" stroke="{ACCENT}" stroke-width="1.5" opacity=".55">
  <path d="M10 10l-10 10 10 10M50 10l10 10-10 10M36 4L24 36"/>
</g>
</svg>
"""


def footer():
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="900" height="80" viewBox="0 0 900 80" role="img" aria-label="">
<defs><linearGradient id="f" x1="0" x2="1"><stop offset="0" stop-color="{ACCENT}"/><stop offset="1" stop-color="{ACCENT_2}"/></linearGradient></defs>
<style>
  .w1 {{ animation: drift 9s ease-in-out infinite alternate; }}
  .w2 {{ animation: drift 13s ease-in-out infinite alternate-reverse; }}
  @keyframes drift {{ from {{ transform: translateX(-40px) }} to {{ transform: translateX(0) }} }}
  @media (prefers-reduced-motion: reduce) {{ * {{ animation: none !important; }} }}
</style>
<path class="w2" d="M-40 46 C 110 16, 260 70, 420 42 S 730 14, 940 40 V80 H-40Z" fill="url(#f)" opacity=".18"/>
<path class="w1" d="M-40 58 C 140 30, 300 78, 470 54 S 760 30, 940 56 V80 H-40Z" fill="url(#f)" opacity=".35"/>
</svg>
"""


# ------------------------------------------------------- showcase cards

CODECITE = {  # from the evaluation in github.com/SmurfCat1234/codecite (86 real bug reports)
    "modes": [("Hybrid (RRF)", 70), ("Dense vectors", 67), ("BM25 only", 56)],
    "stats": [("86", "real bug reports"), ("70 %", "fix file in top 5"), ("75 %", "in top 10"),
              ("360k", "lines of Rust indexed"), ("1", "binary, runs locally")],
}


def wide(width, height, body, label, extra_css=""):
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img" aria-label="{escape(label)}">
<defs>
  <linearGradient id="bar" x1="0" x2="1"><stop offset="0" stop-color="{ACCENT}"/><stop offset="1" stop-color="{ACCENT_2}"/></linearGradient>
  <radialGradient id="gl" cx="0.1" cy="0" r="0.9"><stop offset="0" stop-color="{ACCENT}" stop-opacity=".12"/><stop offset="1" stop-color="{ACCENT}" stop-opacity="0"/></radialGradient>
</defs>
<style>
  .k {{ font: 600 10px {MONO}; fill: {MUTED}; letter-spacing: 1.5px; }}
  .big {{ font: 800 44px {SANS}; fill: url(#bar); }}
  .h {{ font: 700 30px {MONO}; fill: {TEXT}; }}
  .h2 {{ font: 700 17px {SANS}; fill: {TEXT}; }}
  .p {{ font: 400 13px {SANS}; fill: {TEXT}; }}
  .m {{ font: 400 11.5px {SANS}; fill: {MUTED}; }}
  .n {{ font: 700 17px {MONO}; fill: {TEXT}; }}
  .na {{ font: 700 17px {MONO}; fill: {ACCENT}; }}
  .add {{ font: 600 12px {MONO}; fill: #3fb950; }}
  .del {{ font: 600 12px {MONO}; fill: #f85149; }}
  .row {{ opacity: 0; animation: rise .6s ease-out forwards; }}
  .bar {{ transform-box: fill-box; transform-origin: left; transform: scaleX(0); animation: grow 1.1s cubic-bezier(.2,.8,.2,1) forwards; }}
  .cur {{ animation: blink 1s steps(1) infinite; }}
  @keyframes rise {{ from {{ opacity: 0; transform: translateY(6px); }} to {{ opacity: 1; transform: none; }} }}
  @keyframes grow {{ to {{ transform: scaleX(1); }} }}
  @keyframes blink {{ 50% {{ opacity: 0 }} }}
  @media (prefers-reduced-motion: reduce) {{ .row, .bar, .cur {{ animation: none; opacity: 1; transform: none; }} }}
{extra_css}
</style>
<rect x="0.5" y="0.5" width="{width - 1}" height="{height - 1}" rx="12" fill="{PANEL}" stroke="{BORDER}"/>
<rect x="0.5" y="0.5" width="{width - 1}" height="{height - 1}" rx="12" fill="url(#gl)"/>
{body}
</svg>
"""


def codecite_card():
    W = 880
    b = [
        f'<text x="28" y="34" class="k">MY PROJECT</text>',
        f'<text x="{W - 28}" y="34" class="m" text-anchor="end">github.com/{USER}/codecite ↗</text>',
        f'<text x="28" y="82" class="h">codecite</text>',
        f'<rect class="cur" x="178" y="58" width="14" height="28" fill="{ACCENT}"/>',
        f'<text x="28" y="112" class="p">Ask questions about a large codebase and get answers</text>',
        f'<text x="28" y="130" class="p">that cite <tspan font-family="ui-monospace,Consolas,monospace">file:line</tspan>. Rust, tree-sitter, tantivy, ONNX.</text>',
        f'<text x="28" y="152" class="m">Measured on real bug reports fixed after the indexed snapshot.</text>',
        f'<text x="{W - 28}" y="66" class="m" text-anchor="end">Fix file found in the top 5 · higher is better</text>',
    ]
    x0, bw = 560, 200
    for i, (name, pct) in enumerate(CODECITE["modes"]):
        y = 92 + i * 24
        first = i == 0
        b.append(
            f'<g class="row" style="animation-delay:{.2 + i * .12:.2f}s">'
            f'<text x="{x0 - 10}" y="{y + 9}" class="m" text-anchor="end"'
            f'{f' style="fill:{TEXT};font-weight:700"' if first else ""}>{escape(name)}</text>'
            f'<rect x="{x0}" y="{y}" width="{bw}" height="10" rx="5" fill="#1c2616"/></g>'
            f'<rect class="bar" style="animation-delay:{.3 + i * .12:.2f}s" x="{x0}" y="{y}" width="{bw * pct / 100:.1f}" height="10" rx="5" fill="{"url(#bar)" if first else "#4b5563"}"/>'
            f'<text x="{x0 + bw + 10}" y="{y + 9}" class="{"na" if first else "m"}" style="font-size:12px">{pct} %</text>'
        )
    b.append(f'<line x1="28" x2="{W - 28}" y1="176" y2="176" stroke="{BORDER}"/>')
    cw = (W - 56) / len(CODECITE["stats"])
    for i, (v, lbl) in enumerate(CODECITE["stats"]):
        x = 28 + i * cw
        b.append(f'<g class="row" style="animation-delay:{.5 + i * .08:.2f}s"><text x="{x}" y="206" class="{"na" if "%" in v else "n"}">{v}</text>'
                 f'<text x="{x}" y="224" class="m">{escape(lbl)}</text></g>')
    return wide(W, 244, "\n".join(b), "codecite: code question answering with file:line citations; 70 percent of real bug reports find the fix file in the top 5")


def fmt_k(n):
    return f"{n / 1000:.1f}k".replace(".0k", "k") if n >= 1000 else str(n)


def oss_card(s):
    W = 880
    prs = s["pr_list"]
    merged = [p for p in prs if p["state"] == "MERGED"]
    stars = sum(r["stars"] for r in s["repos"].values() if r["merged"])
    adds = sum(p["additions"] for p in merged)
    dels = sum(p["deletions"] for p in merged)
    now = datetime.now(timezone.utc)
    recent = sum(1 for p in merged if p["mergedAt"] and (now - datetime.fromisoformat(p["mergedAt"].replace("Z", "+00:00"))).days <= 90)
    open_ = sum(1 for p in prs if p["state"] == "OPEN")
    projects = len([r for r in s["repos"].values() if r["merged"]])
    b = [
        f'<circle cx="32" cy="30" r="4" fill="#3fb950"><animate attributeName="opacity" values="1;.3;1" dur="2s" repeatCount="indefinite"/></circle>',
        f'<text x="44" y="34" class="k">OPEN SOURCE · LIVE FROM GITHUB</text>',
        f'<text x="{W - 28}" y="34" class="m" text-anchor="end">updated {now:%d %b %Y}</text>',
        f'<text x="28" y="96" class="big">{len(merged)}</text>',
        f'<text x="{28 + 30 * len(str(len(merged))) + 18}" y="78" class="h2">pull requests merged upstream</text>',
        f'<text x="{28 + 30 * len(str(len(merged))) + 18}" y="98" class="m">into {projects} projects with <tspan style="fill:{TEXT};font-weight:700">{fmt_k(stars)}</tspan> combined GitHub stars</text>',
        f'<line x1="28" x2="{W - 28}" y1="124" y2="124" stroke="{BORDER}"/>',
    ]
    cols = [(f'<tspan class="add">+{adds:,}</tspan> <tspan class="del">−{dels:,}</tspan>', "lines changed in merged PRs"),
            (str(len(prs)), "upstream pull requests"),
            (str(recent), "merged in the last 90 days"),
            (str(open_), "in review right now")]
    cw = (W - 56) / len(cols)
    for i, (v, lbl) in enumerate(cols):
        x = 28 + i * cw
        cls = "p" if i == 0 else ("na" if i == 3 else "n")
        b.append(f'<g class="row" style="animation-delay:{.2 + i * .1:.2f}s"><text x="{x}" y="152" class="{cls}">{v}</text>'
                 f'<text x="{x}" y="172" class="m">{escape(lbl)}</text></g>')
    return wide(W, 192, "\n".join(b), f"{len(merged)} pull requests merged upstream into projects with {fmt_k(stars)} combined stars")


# Owners whose name should not appear on the profile cards (still counted in totals).
HIDE_OWNERS = {"secondlife"}


def shown(repo):
    return repo.split("/")[0].lower() not in HIDE_OWNERS


# Housekeeping PRs (translation catalogues, chores) are left out of the latest list.
SKIP_TITLE = re.compile(r"catalogue|i18n|translation|locali[sz]|interface support|languages?|^chore", re.I)


def short(t, n):
    return t if len(t) <= n else t[: n - 1].rstrip() + "…"


def latest_card(s):
    W, rows = 540, 7
    prs = sorted((p for p in s["pr_list"] if shown(p["repository"]["nameWithOwner"]) and not SKIP_TITLE.search(p["title"])), key=lambda p: p["createdAt"], reverse=True)[:rows]
    b = [f'<text x="22" y="32" class="k">LATEST PULL REQUESTS</text>',
         f'<text x="{W - 22}" y="32" class="m" text-anchor="end">all of them ↗</text>']
    for i, p in enumerate(prs):
        y = 62 + i * 44
        merged = p["state"] == "MERGED"
        pill, pc = ("Merged", "#3fb950") if merged else (("In review", "#d29922") if p["state"] == "OPEN" else ("Closed", MUTED))
        repo = p["repository"]["nameWithOwner"]
        date = datetime.fromisoformat(p["createdAt"].replace("Z", "+00:00")).strftime("%d %b")
        b.append(
            f'<g class="row" style="animation-delay:{.15 + i * .08:.2f}s">'
            f'<rect x="22" y="{y - 13}" width="14" height="14" rx="3" fill="none" stroke="{pc}" stroke-width="1.4"/>'
            f'<text x="46" y="{y}" class="p" style="font-weight:600">{escape(short(p["title"], 58))}</text>'
            f'<text x="46" y="{y + 17}" class="m">{escape(repo)} · {date} · </text>'
            f'<text x="{46 + 6.1 * len(repo + " · " + date + " · ")}" y="{y + 17}"><tspan class="add" style="font-size:11px">+{p["additions"]:,}</tspan> <tspan class="del" style="font-size:11px">−{p["deletions"]:,}</tspan></text>'
            f'<rect x="{W - 98}" y="{y - 12}" width="76" height="18" rx="9" fill="{pc}" fill-opacity=".14" stroke="{pc}" stroke-opacity=".5"/>'
            f'<text x="{W - 60}" y="{y + 1}" class="m" text-anchor="middle" style="fill:{pc};font-weight:600;font-size:10.5px">{pill}</text></g>'
        )
    return wide(W, 62 + rows * 44 - 6, "\n".join(b), "Latest upstream pull requests with size and status")


def merged_into_card(s):
    W = 324
    items = sorted(((k, v) for k, v in s["repos"].items() if (v["merged"] or v["open"]) and shown(k)),
                   key=lambda kv: (-kv[1]["merged"], -kv[1]["open"]))[:6]
    top = max((v["merged"] + v["open"] for _, v in items), default=1)
    b = [f'<text x="22" y="32" class="k">WHERE THEY GO</text>']
    for i, (repo, v) in enumerate(items):
        y = 64 + i * 44
        name = repo.split("/")[1] if repo.split("/")[0].lower() == repo.split("/")[1].lower() else repo
        b.append(
            f'<g class="row" style="animation-delay:{.15 + i * .08:.2f}s">'
            f'<text x="22" y="{y}" class="p" style="font-weight:600">{escape(short(name, 26))}</text>'
            f'<text x="22" y="{y + 16}" class="m">★ {fmt_k(v["stars"])}</text>'
            f'<text x="{W - 22}" y="{y}" class="na" text-anchor="end" style="font-size:14px">{v["merged"]}</text>'
            f'<text x="{W - 22}" y="{y + 16}" class="m" text-anchor="end">{v["open"]} open</text>'
            f'<rect x="70" y="{y + 9}" width="{W - 150}" height="5" rx="2.5" fill="#1c2616"/></g>'
            f'<rect class="bar" style="animation-delay:{.25 + i * .08:.2f}s" x="70" y="{y + 9}" width="{max(3, (W - 150) * (v["merged"] + v["open"]) / top):.1f}" height="5" rx="2.5" fill="url(#bar)"/>'
        )
    return wide(W, 62 + 7 * 44 - 6, "\n".join(b), "Pull requests per upstream project, with merged and open counts")


def main():
    OUT.mkdir(exist_ok=True)
    stats = collect()
    (OUT / "header.svg").write_text(header(), encoding="utf-8")
    (OUT / "footer.svg").write_text(footer(), encoding="utf-8")
    (OUT / "codecite.svg").write_text(codecite_card(), encoding="utf-8")
    (OUT / "oss.svg").write_text(oss_card(stats), encoding="utf-8")
    (OUT / "latest-prs.svg").write_text(latest_card(stats), encoding="utf-8")
    (OUT / "merged-into.svg").write_text(merged_into_card(stats), encoding="utf-8")
    print(json.dumps({k: v for k, v in stats.items() if k not in ("repos", "pr_list")}, indent=2))


if __name__ == "__main__":
    main()
