"""Build the animated SVG cards shown on the profile README.

Runs in GitHub Actions (see .github/workflows/profile-cards.yml) once a day.
Reads public data only, through the GraphQL API, with GITHUB_TOKEN.
Python standard library only.
"""

import json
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
    per_repo = defaultdict(lambda: {"merged": 0, "open": 0, "closed": 0})
    cursor = None
    q = f"author:{USER} is:pr -user:{USER}"
    while True:
        d = graphql(
            """query($q:String!,$after:String){search(query:$q,type:ISSUE,first:100,after:$after){
                 pageInfo{hasNextPage endCursor}
                 nodes{... on PullRequest{state repository{nameWithOwner}}}}}""",
            {"q": q, "after": cursor},
        )
        s = d["search"]
        for n in s["nodes"]:
            if not n:
                continue
            per_repo[n["repository"]["nameWithOwner"]][n["state"].lower()] += 1
        if not s["pageInfo"]["hasNextPage"]:
            return per_repo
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
    repos = upstream_prs()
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
    items = sorted(s["repos"].items(), key=lambda kv: -sum(kv[1].values()))[:4]
    top = max((sum(v.values()) for _, v in items), default=1)
    bar_w = 396
    css = """  .bar { transform-box: fill-box; transform-origin: left; transform: scaleX(0);
          animation: grow 1s cubic-bezier(.2,.8,.2,1) forwards; }
  @keyframes grow { to { transform: scaleX(1); } }"""
    body = []
    for i, (repo, st) in enumerate(items):
        y = 66 + i * 40
        total = sum(st.values())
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


def main():
    OUT.mkdir(exist_ok=True)
    stats = collect()
    (OUT / "header.svg").write_text(header(), encoding="utf-8")
    (OUT / "footer.svg").write_text(footer(), encoding="utf-8")
    (OUT / "activity.svg").write_text(activity_card(stats), encoding="utf-8")
    (OUT / "repos.svg").write_text(repos_card(stats), encoding="utf-8")
    print(json.dumps({k: v for k, v in stats.items() if k != "repos"}, indent=2))


if __name__ == "__main__":
    main()
