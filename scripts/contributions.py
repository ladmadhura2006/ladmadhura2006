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


def route(filled):
    """The squares the snake visits: always head for the nearest square that still has contributions."""
    here, left, path, eaten = (0, 0), set(filled), [(0, 0)], {}
    while left:
        goal = min(left, key=lambda c: (abs(c[0] - here[0]) + abs(c[1] - here[1]), c))
        while here != goal:
            col, row = here
            if col != goal[0]:
                col += 1 if goal[0] > col else -1
            else:
                row += 1 if goal[1] > row else -1
            here = (col, row)
            path.append(here)
            if here in left:
                left.remove(here)
                eaten[here] = len(path) - 1
    if here in filled and here not in eaten:
        eaten[here] = 0
    return path, eaten


def draw(weeks):
    step, left, top = 15, 12, 24
    width = left * 2 + len(weeks) * step - 3
    height = top + 7 * step + 9
    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" width="{width}" role="img">',
        f"<title>{USER}'s GitHub contributions over the last year</title>",
        f'<rect x=".5" y=".5" width="{width - 1}" height="{height - 1}" rx="14" fill="#0B0C0C" stroke="#2A2E2C"/>',
    ]
    filled = [(i, d["weekday"]) for i, w in enumerate(weeks) for d in w["contributionDays"] if d["contributionLevel"] != "NONE"]
    path, eaten = route(filled)
    if len(path) < 30:  # almost nothing to eat: take a stroll along the middle row
        path += [(col, 3) for col in range(len(weeks))]
    path += [path[-1]] * 20  # a short rest before everything grows back
    last = len(path) - 1
    loop = f'dur="{last * 0.1:.1f}s" repeatCount="indefinite"'
    last_month, last_x = None, -100
    for i, week in enumerate(weeks):
        x = left + i * step
        month = int(week["contributionDays"][0]["date"][5:7])
        if month != last_month and x - last_x >= 30 and i < len(weeks) - 1:
            parts.append(f'<text x="{x}" y="16" font-family="{FONT}" font-size="12" fill="#8B918D">{MONTHS[month - 1]}</text>')
            last_x = x
        last_month = month
        for day in week["contributionDays"]:
            y = top + day["weekday"] * step
            colour = LEVELS[day["contributionLevel"]]
            gone = ""
            if (i, day["weekday"]) in eaten:
                when = max(eaten[(i, day["weekday"])], 1) / last
                gone = f'<animate attributeName="fill" calcMode="discrete" values="{colour};{LEVELS["NONE"]}" keyTimes="0;{when:.5f}" {loop}/>'
            parts.append(
                f'<rect x="{x}" y="{y}" width="12" height="12" rx="3" fill="{colour}">'
                f'<title>{day["date"]}: {day["contributionCount"]}</title>{gone}</rect>'
            )
    parts.append(snake(path, eaten, left, top, step, loop))
    parts.append("</svg>")
    return "\n".join(parts)


def snake(path, eaten, left, top, step, loop):
    """A snake that starts short and grows by one block for every square it eats (up to 14)."""
    last = len(path) - 1
    meals = sorted(eaten.values())
    points = [(left + c * step, top + r * step) for c, r in path]
    blocks = []
    for n in range(min(4 + len(meals), 14) - 1, 0, -1):  # tail first, so the head is drawn on top
        trail = [points[max(0, k - n)] for k in range(len(points))]
        xs = ";".join(str(x) for x, _ in trail)
        ys = ";".join(str(y) for _, y in trail)
        grow = ""
        if n >= 4:
            when = max(meals[n - 4], 1) / last
            grow = f'<animate attributeName="opacity" calcMode="discrete" values="0;1" keyTimes="0;{when:.5f}" {loop}/>'
        blocks.append(
            f'<rect x="{trail[0][0]}" y="{trail[0][1]}" width="12" height="12" rx="4" fill="{"#C9D8C4" if n % 2 else "#A9C5A0"}"{" opacity=\'0\'" if n >= 4 else ""}>'
            f'<animate attributeName="x" values="{xs}" {loop}/><animate attributeName="y" values="{ys}" {loop}/>{grow}</rect>'
        )
    move = ";".join(f"{x} {y}" for x, y in points)
    blocks.append(
        f'<g transform="translate({points[0][0]} {points[0][1]})">'
        f'<animateTransform attributeName="transform" type="translate" values="{move}" {loop}/>'
        '<rect x="-1" y="-1" width="14" height="14" rx="5" fill="#ECEEEC"/>'
        '<circle cx="3.5" cy="4" r="1.7" fill="#0B0C0C"/><circle cx="8.5" cy="4" r="1.7" fill="#0B0C0C"/></g>'
    )
    return "".join(blocks)


if __name__ == "__main__":
    svg = draw(fetch_weeks())
    with open("assets/contributions.svg", "w", encoding="utf-8") as file:
        file.write(svg)
