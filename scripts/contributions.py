"""Draws your GitHub contribution graph as assets/contributions.svg (no extra libraries)."""
import json
import os
import urllib.request

USER = os.environ.get("GH_USER", "ladmadhura2006")
LEVELS = {
    "NONE": "#141616",
    "FIRST_QUARTILE": "#2F3B2D",
    "SECOND_QUARTILE": "#56704F",
    "THIRD_QUARTILE": "#7F9D77",
    "FOURTH_QUARTILE": "#C4DDBB",
}
FONT = "-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif"
MONTHS = "Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split()
QUERY = """query($login: String!) { user(login: $login) { contributionsCollection {
  contributionCalendar { weeks { contributionDays { date weekday contributionCount contributionLevel } } }
} } }"""


def fetch_weeks():
    request = urllib.request.Request(
        "https://api.github.com/graphql",
        data=json.dumps({"query": QUERY, "variables": {"login": USER}}).encode(),
        headers={"Authorization": f"bearer {os.environ['GITHUB_TOKEN']}", "User-Agent": USER},
    )
    with urllib.request.urlopen(request, timeout=30) as response:
        result = json.load(response)
    if "errors" in result:
        raise SystemExit(result["errors"])
    return result["data"]["user"]["contributionsCollection"]["contributionCalendar"]["weeks"]


def draw(weeks):
    step, left, top = 15, 20, 36
    width = left * 2 + len(weeks) * step - 3
    height = top + 7 * step + 14
    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" width="{width}" role="img">',
        f"<title>{USER}'s GitHub contributions over the last year</title>",
        f'<rect x=".5" y=".5" width="{width - 1}" height="{height - 1}" rx="14" fill="#0B0C0C" stroke="#2A2E2C"/>',
    ]
    last_month, last_x = None, -100
    for i, week in enumerate(weeks):
        x = left + i * step
        month = int(week["contributionDays"][0]["date"][5:7])
        if month != last_month and x - last_x >= 30 and i < len(weeks) - 1:
            parts.append(f'<text x="{x}" y="24" font-family="{FONT}" font-size="12" fill="#8B918D">{MONTHS[month - 1]}</text>')
            last_x = x
        last_month = month
        for day in week["contributionDays"]:
            y = top + day["weekday"] * step
            parts.append(
                f'<rect x="{x}" y="{y}" width="12" height="12" rx="3" fill="{LEVELS[day["contributionLevel"]]}">'
                f'<title>{day["date"]}: {day["contributionCount"]}</title></rect>'
            )
    parts.append("</svg>")
    return "\n".join(parts)


if __name__ == "__main__":
    svg = draw(fetch_weeks())
    with open("assets/contributions.svg", "w", encoding="utf-8") as file:
        file.write(svg)
