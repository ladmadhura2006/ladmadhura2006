"""Draws the banner, intro card, divider and cat board. Edit PHRASES to change what the cat writes."""
import math
from pathlib import Path

# A-Z letters available: A B C D E F G H I K L M N O P R S T U W Y, plus "." (keep lines to 14 characters)
PHRASES = ["HELLO WORLD", "STAY CURIOUS", "KEEP BUILDING", "THINK. CREATE", "TRY SOMETHING", "ONE MORE IDEA",
           "LEARN BY DOING", "MADE WITH CODE", "HAPPY CODING", "MAKE IT FUN", "DREAM BIG", "SMALL STEPS",
           "DEBUG MODE ON", "SHIP IT"]
BANNER = ["Turning Ideas into Reality", "Welcome to My Little Corner of GitHub", "AI/ML Learner &amp; Creative Builder",
          "Experimenting, Creating &amp; Building", "From Random Ideas to Real Projects", "Learning Something New Every Day",
          "Code. Create. Experiment. Repeat."]
BG, PANEL, LINE, TEXT, MUTED, ACC = "#0B0C0C", "#141616", "#2A2E2C", "#ECEEEC", "#8B918D", "#A9C5A0"
PORTRAIT = r"""
---=========+====+++++++++++++++++=========================++++=
-:::--==+++++++++=++++**+++++++++=++============================
'..'-++++++++++++**++*csc*****++=+++++=========================-
   .'+ssc**+++++ccccccssc*cc**c*++-===:':----::--====-========--
    .'=c##cc*+***csccsscccsscccsc+*+-=:.'.......':-::::'::=====:
     .':=cs#c+-*ssccssccccsssscccccc+=*: .. . . ..  .     ':'''.
      ..':=*=:+cssccccs#%%%@@%%%##sc*++*:..''..                 
=' '''':'''-:-cccc*cs#%%%%%%%%%%%%#s*==**:-=+=-' ...'..'::..    
:. ....-'.:+'+sc++c#%%%%%%%%%%%%%%%%#*++==...... .  .        ...
    ..  . +*:*==+ccssss##%%%%%%#sc*++=-:-+.   .            .'''.
    :...''+c=-.':-::''':-+***+=:'.....' -*-::::'               .
   .'.--==+c*:-'::.       ....         .=*+++=:'                
   .'.-===css+ss-.        .=+.         .-=-+++-'.               
   .'.---+*cc*#%*'       .=#%*:       '..+c*++-:.               
   .:.==-=**c*s##*:'...':*###ss+:'.':-:..:***+=:'               
   .'.====*ssccs#s*++=+c#%#c*s%%#c+++-'...+c++=:'               
   .'.===+=+csccssc***c##sc+=*cssc*+-'....:cc*+:'.              
   ''.===+===**=+*cscc****+++======-:'':'-=c***:'. .            
   '''=====*c*+===-=css###%%##sc='.''':-=c*+=:--''..            
   '''====+csccs#ssccccsssscccc*=''::'.-cc+=***=''..            
   '''===+cc**sss##%#########ssc+=-::=+ccc*=-=*+::.....         
   '''==+=*s*s%%%%#s##########s*cs*+*ssc++++--**-:'.......      
   '''===*c#%%%%%%%cs%########scsccssccs*++*-'=*+:'......... .  
  .:':--=c##%%%%%%%sc########sscc+=+cs*+ccs%#--==-:...........  
   '':=+s%####%%%%%c*########scc****ccs#%%%%%%s+-=:'............
   '.:*s########%sc+cs######sscc*cs##%%%%%%%%%@%s+::'...........
   ''=#####s*c**+-::-+######ssc+=*c##%%%%%%%%%%%%%c*-:''........
  .':c####sc*++=:'':::=+*ccc*+===*cs##%%%%%%%%%%%%%%%s*=:'''....
  .:=####ssc*++='':::::::------=*cs#%%%%%%%%%%%%%%%%%%%%s+:'....
  .:+####sc**+=:''::----======++cs#%%%%%%%%%%%%%%%%%%%%%%%#c+-:'
''''=s#ssc***+=:::-=*cc*++++***cs#%%%%%%%%%%%%%%%%%%#%##%%%%%##s
.'''-*sccc***+--=*cs##%#sssscss##%%%%%%%%%%sc**ccccccc*c###s###%
..'.::=+===-=--*s###%%%%%%%%%%%%%%%%%%%%%%%s*++==-:'::::-=cs%%##
:''': .':-. .'+s###%%%%%%%%%%%%%%%%%%%%%%%%%s++++==-'.   .':=*s#
'''''   .'  :*ccs####%%%%%%%%%%%%%%%%%%%%%%%%s*=====:     ....'-
          '-*ccss######%%%%%%%%%%%%%%%%%%%%%%%s+=--==.    ......
 .       :*css##%%%%%%%%%%@@%%%%%%%%%%%%%%%%%%#c=---=-     .....
 '.     .-cs#%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%#s*=---=' .. .....
"""  # ASCII version of the GitHub profile picture
MONO = "ui-monospace,SFMono-Regular,Menlo,Consolas,'DejaVu Sans Mono',monospace"
OUT = Path("assets")


def svg(name, w, h, title, body, top=0):
    (OUT / name).write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 {top} {w} {h}" width="{w}" role="img">'
        f"<title>{title}</title>{body}</svg>", encoding="utf-8")


def banner():
    w, h, fs, slot = 840, 96, 31, 4.0
    total, body = slot * len(BANNER), ""
    for i, line in enumerate(BANNER):
        width = round(len(line.replace("&amp;", "&")) * fs * 0.6)
        x, s, d = (w - width) / 2, i * slot / total, slot / total
        k = [s, s + d * .40, s + d * .82, s + d * .97]
        times, sizes = ([0, k[1], k[2], k[3], 1], [0, width, width, 0, 0]) if i == 0 else ([0, k[0], k[1], k[2], k[3], 1], [0, 0, width, width, 0, 0])
        kt = ";".join(f"{min(v, 1):.4f}" for v in times)
        ws = ";".join(str(v) for v in sizes)
        xs = ";".join(f"{x + v + 4:.0f}" for v in sizes)
        if i == 0:
            ov, ot = "1;0;0", f"0;{d:.4f};1"
        elif i == len(BANNER) - 1:
            ov, ot = "0;1;1", f"0;{s:.4f};1"
        else:
            ov, ot = "0;1;0;0", f"0;{s:.4f};{s + d:.4f};1"
        base = width if i == 0 else 0
        loop = f'dur="{total}s" repeatCount="indefinite"'
        body += (f'<clipPath id="c{i}"><rect x="{x:.0f}" y="18" height="60" width="{base}"><animate attributeName="width" values="{ws}" keyTimes="{kt}" {loop}/></rect></clipPath>'
                 f'<text x="{x:.0f}" y="59" font-family="{MONO}" font-size="{fs}" font-weight="700" fill="url(#ink)" textLength="{width}" lengthAdjust="spacingAndGlyphs" clip-path="url(#c{i})">{line}</text>'
                 f'<rect x="{x + base + 4:.0f}" y="31" width="3" height="36" fill="{ACC}" opacity="{1 if i == 0 else 0}"><animate attributeName="x" values="{xs}" keyTimes="{kt}" {loop}/>'
                 f'<animate attributeName="opacity" calcMode="discrete" values="{ov}" keyTimes="{ot}" {loop}/></rect>')
    svg("header.svg", w, h, "Turning Ideas into Reality. Welcome to Madhura Lad's little corner of GitHub.",
        f'<defs><linearGradient id="ink" gradientUnits="userSpaceOnUse" x1="60" x2="780" y1="0" y2="0"><stop stop-color="{TEXT}"/><stop offset=".5" stop-color="{TEXT}"/><stop offset="1" stop-color="{ACC}"/></linearGradient>'
        f'<clipPath id="card"><rect width="{w}" height="{h}" rx="18"/></clipPath></defs><g clip-path="url(#card)"><rect width="{w}" height="{h}" fill="{BG}"/>'
        f'{body}</g>'
        f'<rect x=".5" y=".5" width="{w - 1}" height="{h - 1}" rx="18" fill="none" stroke="{LINE}"/>')


def portrait(x, y):
    """Draws the ASCII rows, shading each character and fading the background so the subject stands out."""
    ramp, shades = " .':-=+*cs#%@", ["#3A3F3C", "#4E544F", "#6C746E", "#949C95", "#C3CAC3", "#F4F6F4"]
    lines = ""
    for r, row in enumerate(PORTRAIT.strip("\n").split("\n")):
        runs = []
        for c, char in enumerate(row.ljust(64)):
            distance = ((c - 26) / 22) ** 2 + ((r - 25) / 18) ** 2   # 1.0 is the edge of the subject
            keep = max(0.3, min(1.0, 1.9 - distance))
            tone = ramp.index(char) / 12
            shade = shades[min(5, int(tone ** 1.35 * keep * 6.4))]
            if runs and runs[-1][0] == shade:
                runs[-1][1] += char
            else:
                runs.append([shade, char])
        spans = "".join(f'<tspan fill="{shade}">{chars}</tspan>' for shade, chars in runs)
        lines += f'<text x="{x}" y="{y + (r + 1) * 7.2:.1f}" textLength="268.8" lengthAdjust="spacingAndGlyphs" xml:space="preserve">{spans}</text>'
    return f'<g font-family="{MONO}" font-size="7.4" font-weight="700">{lines}</g>'


def card(name, w, h, px, cx, top):
    def text(y, value, fs, colour, extra=""):
        return f'<text x="{cx}" y="{top + y}" font-size="{fs}" fill="{colour}" {extra}>{value}</text>'
    intro = ["I like turning ideas into working projects,", "trying new tools, and staying curious", "about all kinds of tech."]
    body = (text(0, "Madhura Lad", 32, TEXT, 'font-weight="700"') + text(30, "Computer Science Engineering", 15, ACC)
            + text(52, "3rd Year Student", 14, MUTED) + f'<path d="M{cx - 60} {top + 72}h120" stroke="{LINE}" stroke-width="2"/>'
            + "".join(text(104 + i * 23, line, 14, TEXT) for i, line in enumerate(intro))
            + text(190, "focus: AI/ML  ·  mode: learning + building", 12, MUTED))
    svg(name, w, h, "ASCII portrait and short introduction of Madhura Lad",
        f'<rect x="1" y="1" width="{w - 2}" height="{h - 2}" rx="14" fill="{BG}" stroke="{LINE}" stroke-width="2"/>{portrait(px, 12)}'
        f'<g font-family="{MONO}" text-anchor="middle">{body}</g>')


GLYPHS = {  # each letter is a few strokes on a 46 x 70 grid
    "A": "0,70 23,0 46,70|10,44 36,44", "B": "0,35 0,0 32,0 44,16 32,35 0,35 0,70 34,70 46,52 34,35",
    "C": "46,12 32,0 14,0 0,18 0,52 14,70 32,70 46,58", "D": "0,0 0,70 28,70 46,50 46,20 28,0 0,0",
    "E": "46,0 0,0 0,70 46,70|0,35 34,35", "F": "46,0 0,0 0,70|0,35 34,35",
    "G": "46,12 32,0 14,0 0,18 0,52 14,70 32,70 46,58 46,40 28,40", "H": "0,0 0,70|46,0 46,70|0,35 46,35",
    "I": "8,0 38,0|23,0 23,70|8,70 38,70", "K": "0,0 0,70|46,0 0,40|15,27 46,70", "L": "0,0 0,70 46,70",
    "M": "0,70 0,0 23,38 46,0 46,70", "N": "0,70 0,0 46,70 46,0", "O": "14,0 32,0 46,18 46,52 32,70 14,70 0,52 0,18 14,0",
    "P": "0,70 0,0 34,0 46,17 34,35 0,35", "R": "0,70 0,0 34,0 46,17 34,35 0,35 46,70",
    "S": "46,10 34,0 12,0 0,10 0,24 12,35 34,35 46,46 46,60 34,70 12,70 0,60", "T": "0,0 46,0|23,0 23,70",
    "U": "0,0 0,46 4,60 13,68 23,70 33,68 42,60 46,46 46,0", "W": "0,0 10,70 23,26 36,70 46,0",
    "Y": "0,0 23,34 46,0|23,34 23,70", ".": "4,66 10,66 10,70 4,70 4,66",
}
CAT = ["..X..........X..", "..XX........XX..", "..XPX......XPX..", "..XPPXXXXXXPPX..", "..XXXXXXXXXXXX..",
       ".XXXXXXXXXXXXXX.", ".XXXXXXXXXXXXXX.", ".XXXXXXXXXXXXXX.", ".XXXXXXXPXXXXXX.", ".XXXXXXXXXXXXXX.", "..XXXXXXXXXXXX.."]


def layout(phrase):
    x0 = 350 - (len(phrase) * 44 - 13) / 2
    strokes = []
    for i, char in enumerate(phrase):
        if char != " ":
            for stroke in GLYPHS[char].split("|"):
                points = [tuple(map(int, p.split(","))) for p in stroke.split()]
                strokes.append([(round(x0 + i * 44 + x * .68, 1), round(106 + y * .68, 1)) for x, y in points])
    return strokes


def board():
    frames, groups, writes, holds, wipes, t = [], [], [], [], [], 0.0
    dist = math.dist
    for phrase in PHRASES:
        strokes = layout(phrase)
        total = (sum(dist(a, b) for s in strokes for a, b in zip(s, s[1:]))
                 + .35 * sum(dist(a[-1], b[0]) for a, b in zip(strokes, strokes[1:])))
        speed, begin, spans = total / 5.0, t, []
        frames.append((t, strokes[0][0]))
        for n, s in enumerate(strokes):
            if n:
                t += dist(strokes[n - 1][-1], s[0]) * .35 / speed
                frames.append((t, s[0]))
            start = t
            for a, b in zip(s, s[1:]):
                t += dist(a, b) / speed
                frames.append((t, b))
            spans.append((start, t))
        writes.append((begin, t + .2))
        groups.append((strokes, spans))
        frames += [(t + .5, (590, 232)), (t + 2.6, (590, 232))]
        holds.append((t + .5, t + 2.6))
        e = t + 3.0
        zig = [(70, 110), (160, 150), (260, 110), (350, 150), (440, 110), (540, 150), (640, 124)]
        frames += [(e + i * .28, p) for i, p in enumerate(zig)]
        wipes.append([(e + i * .28, x) for i, (x, _) in enumerate(zig[:-1])] + [(e + 6 * .28, 700)])
        t = e + 6 * .28 + .7
    frames.append((t, frames[0][1]))
    length = t

    def k(seconds):
        return f"{min(seconds / length, 1):.5f}"

    kt = ";".join(k(f[0]) for f in frames)
    loop = f'dur="{length:.2f}s" repeatCount="indefinite"'

    def windows(spans):
        keys, values = [0.0], ["1" if spans[0][0] == 0 else "0"]
        for a, b in spans:
            if a > 0:
                keys.append(a)
                values.append("1")
            keys.append(b)
            values.append("0")
        return f'<animate attributeName="opacity" calcMode="discrete" values="{";".join(values)}" keyTimes="{";".join(map(k, keys))}" {loop}/>'

    def move(values):
        return f'<animateTransform attributeName="transform" type="translate" values="{";".join(values)}" keyTimes="{kt}" {loop}/>'

    def change(name, values):
        return f'<animate attributeName="{name}" values="{";".join(f"{v:.1f}" for v in values)}" keyTimes="{kt}" {loop}/>'

    clips, written = "", ""
    for n, ((strokes, spans), wipe) in enumerate(zip(groups, wipes)):
        xs = ";".join(str(x) for _, x in wipe)
        times = ";".join(k(s) for s, _ in wipe)
        clips += (f'<clipPath id="w{n}"><rect y="0" width="700" height="320" x="0"><animate attributeName="x" values="0;0;{xs};700" '
                  f'keyTimes="0;{k(wipe[0][0] - .01)};{times};1" {loop}/></rect></clipPath>')
        paths = ""
        for s, (a, b) in zip(strokes, spans):
            d = "M" + "L".join(f"{x} {y}" for x, y in s)
            if a > 0:
                extra = (f'<animate attributeName="opacity" calcMode="discrete" values="0;1" keyTimes="0;{k(a)}" {loop}/>'
                         f'<animate attributeName="stroke-dashoffset" values="1;1;0;0" keyTimes="0;{k(a)};{k(b)};1" {loop}/>')
            else:
                extra = f'<animate attributeName="stroke-dashoffset" values="1;0;0" keyTimes="0;{k(b)};1" {loop}/>'
            hidden = ' opacity="0"' if n else ""
            paths += f'<path d="{d}" pathLength="1" stroke-dasharray="1 1"{hidden}>{extra}</path>'
        written += f'<g clip-path="url(#w{n})">{paths}</g>'

    head = "".join(f'<rect x="{-48 + c * 6}" y="{180 + r * 6}" width="6.3" height="6.3" fill="{TEXT if v == "X" else ACC}"/>'
                   for r, row in enumerate(CAT) for c, v in enumerate(row) if v != ".")
    pen = [p for _, p in frames]
    cx = [min(max(p[0] - 58, 82), 560) for p in pen]
    paw = f'fill="{TEXT}" stroke="{BG}" stroke-width="2"'
    happy = (f'<g opacity="0">{windows(holds)}<rect x="-30" y="210" width="62" height="20" fill="{TEXT}"/>'
             f'<path d="M-28 224l7 -8 7 8M14 224l7 -8 7 8" fill="none" stroke="{BG}" stroke-width="4"/></g>')
    cat = (f'<g transform="translate({cx[0]:.1f} 0)">{move([f"{v:.1f} 0" for v in cx])}'
           f'<path class="tail" d="M-30 292C-72 292 -70 250 -56 238" fill="none" stroke="{TEXT}" stroke-width="11" stroke-linecap="round"/>'
           f'<rect x="-34" y="240" width="68" height="58" rx="22" fill="{TEXT}"/>{head}'
           f'<g class="blink"><rect x="-26" y="214" width="10" height="13" fill="{BG}"/><rect x="16" y="214" width="10" height="13" fill="{BG}"/></g>{happy}'
           f'<rect x="-28" y="288" width="22" height="12" rx="6" {paw}/><rect x="6" y="288" width="22" height="12" rx="6" {paw}/></g>')
    arm = (f'<line x1="{cx[0] + 28:.1f}" y1="256" x2="{pen[0][0]}" y2="{pen[0][1] + 14}" stroke="{TEXT}" stroke-width="12" stroke-linecap="round">'
           f'{change("x1", [v + 28 for v in cx])}{change("x2", [p[0] for p in pen])}{change("y2", [p[1] + 14 for p in pen])}</line>')
    erasing = [(w[0][0] - .2, w[-1][0] + .1) for w in wipes]
    tools = (f'<g transform="translate({pen[0][0]} {pen[0][1]})">{move([f"{x} {y}" for x, y in pen])}'
             f'<g>{windows(writes)}<path d="M0 0L2 14" stroke="{ACC}" stroke-width="7" stroke-linecap="round"/></g>'
             f'<g opacity="0">{windows(erasing)}<rect x="-22" y="-12" width="44" height="26" rx="5" fill="{ACC}"/></g>'
             f'<circle cy="15" r="11" {paw}/></g>')
    style = ("<style>.blink{animation:bk 4s infinite;transform-box:fill-box;transform-origin:center}@keyframes bk{0%,92%,100%{transform:scaleY(1)}95%{transform:scaleY(.1)}}"
             ".tail{animation:tl 2.4s ease-in-out infinite;transform-origin:-30px 292px}@keyframes tl{0%,100%{transform:rotate(-7deg)}50%{transform:rotate(9deg)}}</style>")
    svg("cat-board.svg", 700, 226, "A cat writes short notes on a board, erasing each one",
        f'{style}<defs>{clips}</defs><rect x="1" y="83" width="698" height="224" rx="14" fill="{BG}" stroke="{LINE}" stroke-width="2"/>'
        f'<rect x="44" y="90" width="612" height="168" rx="10" fill="{PANEL}" stroke="{LINE}" stroke-width="4"/>'
        f'<rect x="30" y="256" width="640" height="7" rx="3" fill="{LINE}"/>'
        f'<g fill="none" stroke="{TEXT}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round">{written}</g>{cat}{arm}{tools}', top=82)


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    banner()
    card("profile-card.svg", 720, 300, 14, 506, 61)
    card("profile-card-mobile.svg", 400, 536, 66, 200, 322)
    (OUT / "divider.svg").write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 840 8" width="840"><rect x="370" y="3" width="100" height="2" rx="1" fill="{ACC}"/></svg>')
    board()
