"""Rebuild the static artwork and README.md.   python tools/build.py
Live stats (stats.svg, contrib.svg, languages.svg) come from tools/stats.py.
To add a project, copy one block in tools/projects.json and run this again."""
import base64, json, sys, os
sys.path.insert(0, os.path.dirname(__file__))
from theme import *

A = ROOT / "assets"
PROJECTS = json.loads((ROOT / "tools" / "projects.json").read_text(encoding="utf-8"))
LANES = [("Attack", "pk", "target"), ("Detect", "og", "pulse"), ("Recover", "bl", "restore"), ("Protect", "gr", "lock"), ("Assist", "vi", "registry")]


def put(rel, content):
    p = A / rel
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(content, encoding="utf-8")


def banner():
    photo = base64.b64encode((ROOT / "tools" / "photo.jpg").read_bytes()).decode()
    roles = [("Cybersecurity researcher", C["cy"]), ("Python tool builder", C["gr"]), ("Bug bounty researcher", C["og"]), ("AI-assisted pentesting", C["pk"])]
    defs = (f'<clipPath id="face"><circle cx="132" cy="160" r="82"/></clipPath>'
            f'<clipPath id="type"><rect x="250" y="56" width="0" height="34"><animate attributeName="width" from="0" to="150" dur="1.1s" fill="freeze"/></rect></clipPath>'
            f'<linearGradient id="ring" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{C["cy"]}"/><stop offset=".5" stop-color="{C["vi"]}"/><stop offset="1" stop-color="{C["pk"]}"/></linearGradient>'
            f'<linearGradient id="sweep" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{C["gr"]}" stop-opacity="0"/><stop offset="1" stop-color="{C["gr"]}" stop-opacity=".45"/></linearGradient>'
            f'<linearGradient id="nm" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#fff"/><stop offset="1" stop-color="#b8c4ff"/></linearGradient>')
    b = panel(900, 320, 20)
    # radar
    rx, ry = 770, 160
    b += f'<g opacity=".95">'
    for r in (36, 72, 108):
        b += f'<circle cx="{rx}" cy="{ry}" r="{r}" fill="none" stroke="{C["edge"]}" stroke-width="1.2"/>'
    b += f'<path d="M{rx-118} {ry}H{rx+118}M{rx} {ry-118}V{ry+118}" stroke="{C["edge"]}" stroke-width="1"/>'
    b += (f'<g><path d="M{rx} {ry} L{rx+108} {ry} A108 108 0 0 0 {rx+108*0.866:.1f} {ry-54:.1f} Z" fill="url(#sweep)"/>'
          f'<animateTransform attributeName="transform" type="rotate" from="0 {rx} {ry}" to="360 {rx} {ry}" dur="6s" repeatCount="indefinite"/></g>')
    for i, (dx, dy, col) in enumerate([(-50, -40, C["cy"]), (60, 30, C["pk"]), (-20, 70, C["og"]), (80, -60, C["vi"]), (-80, 20, C["gr"])]):
        b += (f'<circle cx="{rx+dx}" cy="{ry+dy}" r="4" fill="{col}"><animate attributeName="opacity" values="0.15;1;0.15" dur="3s" begin="{i*0.6}s" repeatCount="indefinite"/>'
              f'<animate attributeName="r" values="3;6;3" dur="3s" begin="{i*0.6}s" repeatCount="indefinite"/></circle>')
    b += f'<circle cx="{rx}" cy="{ry}" r="4" fill="{C["gr"]}"/></g>'
    b += text(rx, 296, "scan: running", 11, C["gr"], 400, True, "middle")
    # photo
    b += (f'<g transform="rotate(0 132 160)"><circle cx="132" cy="160" r="94" fill="none" stroke="url(#ring)" stroke-width="3" stroke-dasharray="14 9">'
          f'<animateTransform attributeName="transform" type="rotate" from="0 132 160" to="360 132 160" dur="24s" repeatCount="indefinite"/></circle></g>'
          f'<circle cx="132" cy="160" r="84" fill="{C["panel2"]}"/>'
          f'<image href="data:image/jpeg;base64,{photo}" x="50" y="78" width="164" height="164" clip-path="url(#face)" preserveAspectRatio="xMidYMid slice"/>')
    # text
    b += f'<g clip-path="url(#type)">{text(250, 80, "$ whoami", 24, C["cy"], 600, True)}</g>'
    b += text(250, 142, "Manish Jaju", 58, "url(#nm)", 800)
    for i, (r, col) in enumerate(roles):
        b += (f'<g opacity="0">{text(250, 186, "> " + r, 24, col, 600, True)}'
              f'<animate attributeName="opacity" values="0;1;1;0;0" keyTimes="0;.04;.21;.25;1" dur="12s" begin="{i*3}s" repeatCount="indefinite"/></g>')
    b += text(250, 218, "@m524security · Bengaluru, India", 15, C["mut"], 400, True)
    x = 250
    for s, col in (("CEH certified", C["gr"]), ("B.Tech 2027", C["bl"]), ("Open to internships", C["am"])):
        p, w = pill(x, 242, s, col, 13, 12, 28)
        b += p
        x += w + 10
    return svg(900, 320, b, "Manish Jaju, cybersecurity researcher and Python tool builder, Bengaluru. Open to internships.", defs=defs)


def button(label, sub, colour, kind, slug=None, g=None, primary=False):
    w, h = 156, 48
    fill = f'fill="url(#pg)"' if primary else f'fill="{C["panel2"]}"'
    stroke = "none" if primary else colour
    defs = f'<linearGradient id="pg" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{C["cy"]}"/><stop offset="1" stop-color="{C["vi"]}"/></linearGradient>'
    ink = "#0a0f1e" if primary else C["ink"]
    b = f'<rect x=".5" y=".5" width="{w-1}" height="{h-1}" rx="12" {fill} stroke="{stroke}" stroke-opacity=".7"/>'
    if slug:
        b += logo(slug, 16, 13, 22)
    elif kind == "in":
        b += f'<rect x="16" y="13" width="22" height="22" rx="5" fill="{colour}"/>' + text(27, 30, "in", 15, "#fff", 800, False, "middle")
    else:
        b += glyph(g, 16, 13, 22, ink if primary else colour)
    b += text(48, 22, label, 15, ink, 700) + text(48, 37, sub, 10.5, ink if primary else C["mut"], 400, True, extra='opacity=".8"')
    b += glyph("arrow", 130, 17, 14, ink if primary else colour, 2.2)
    return svg(w, h, b, label, defs=defs)


def status():
    b = panel(900, 52, 14)
    b += f'<circle cx="34" cy="26" r="5" fill="{C["gr"]}"><animate attributeName="r" values="4;8;4" dur="2s" repeatCount="indefinite"/><animate attributeName="opacity" values="1;.35;1" dur="2s" repeatCount="indefinite"/></circle>'
    b += text(52, 31, "Open to internships and entry-level security roles", 15, C["ink"], 600)
    b += text(864, 31, "B.Tech Cybersecurity · Dayananda Sagar University · 2027", 12, C["mut"], 400, True, "end")
    return svg(900, 52, b, "Open to internships and entry-level security roles. B.Tech Cybersecurity, Dayananda Sagar University, 2027.")


def stack():
    groups = [
     ("Languages", C["cy"], [("python", "Python"), ("c", "C"), ("cplusplus", "C++"), ("openjdk", "Java"), ("gnubash", "Bash")]),
     ("Security standards", C["pk"], [("owasp", "OWASP"), (None, "MITRE ATT&CK"), ("hackerone", "HackerOne"), ("bugcrowd", "Bugcrowd"), ("intigriti", "Intigriti")]),
     ("Frameworks and tools", C["gr"], [("fastapi", "FastAPI"), ("flask", "Flask"), ("react", "React"), ("wireshark", "Wireshark"), ("linux", "Linux"), ("docker", "Docker")]),
     ("AI and platforms", C["vi"], [("ollama", "Ollama"), ("anthropic", "Claude"), ("numpy", "NumPy"), (None, "AWS"), ("git", "Git"), ("githubactions", "Actions"), ("vercel", "Vercel")]),
    ]
    h = 40 + len(groups) * 92
    b = panel(900, h) + text(36, 38, "// tech stack", 13, C["og"], 600, True)
    for gi, (name, col, items) in enumerate(groups):
        y = 56 + gi * 92
        b += f'<rect x="36" y="{y}" width="3" height="68" rx="1.5" fill="{col}"/>' + text(50, y + 14, name, 12, col, 600, True)
        for i, (slug, label) in enumerate(items):
            x = 50 + i * 118
            b += f'<g><rect x="{x}" y="{y+24}" width="108" height="44" rx="10" fill="{C["panel2"]}" stroke="{C["edge"]}"/>'
            if slug:
                b += logo(slug, x + 10, y + 34, 24)
                b += text(x + 42, y + 51, label, 12.5, C["ink"], 600)
            else:
                b += text(x + 54, y + 51, label, 12.5, C["ink"], 700, False, "middle")
            b += f'<animate attributeName="opacity" from="0" to="1" dur=".5s" begin="{(gi*0.15 + i*0.06):.2f}s" fill="freeze"/></g>'
    return svg(900, h, b, "Tech stack: " + ", ".join(l for _, _, it in groups for _, l in it))


def lifecycle():
    b = panel(900, 252) + text(36, 38, "// project map: attack, detect, recover, protect, assist", 13, C["bl"], 600, True)
    cw = 168
    for i, (lane, ck, ic) in enumerate(LANES):
        col = C[ck]
        x = 36 + i * (cw + 6)
        b += f'<rect x="{x}" y="56" width="{cw}" height="176" rx="12" fill="{C["panel2"]}" stroke="{C["edge"]}"/>'
        b += f'<rect x="{x}" y="56" width="{cw}" height="4" rx="2" fill="{col}"/>'
        b += glyph(ic, x + 14, 72, 22, col) + text(x + 44, 89, lane, 16, C["ink"], 700)
        items = [p for p in PROJECTS if p["lane"] == lane]
        for j, p in enumerate(items):
            b += f'<circle cx="{x+20}" cy="{118+j*26}" r="3.5" fill="{col}"/>' + text(x + 32, 122 + j * 26, p["name"], 13, C["mut"], 500)
        if i < 4:
            b += f'<path d="M{x+cw-2} 144h10" stroke="{C["dim"]}" stroke-width="2" stroke-dasharray="3 3"><animate attributeName="stroke-dashoffset" from="12" to="0" dur="1s" repeatCount="indefinite"/></path>'
    return svg(900, 252, b, "Project map: Attack (" + ", ".join(p["name"] for p in PROJECTS if p["lane"] == "Attack") + "), Detect, Recover, Protect, Assist")


def card(p):
    w, h = 440, 246
    col = C[p["color"]]
    lines = wrap(p["desc"], 52, 4)
    b = panel(w, h, 16)
    b += f'<rect x="1" y="1" width="{w-2}" height="4" rx="2" fill="{col}"/>'
    b += f'<circle cx="48" cy="52" r="24" fill="{col}" fill-opacity=".14" stroke="{col}" stroke-opacity=".6"/>' + glyph(p["icon"], 36, 40, 24, col)
    b += text(86, 50, p["name"], 24, C["ink"], 700) + text(86, 70, p["type"], 12, C["mut"], 400, True)
    pl, _ = pill(w - 24 - int(len(p["lane"]) * 7.2 + 20), 16, p["lane"].upper(), col, 10.5, 10, 22)
    b += pl
    for i, ln in enumerate(lines):
        b += text(26, 108 + i * 20, ln, 13.5, C["ink"], 400, extra='opacity=".9"')
    x, y = 26, h - 62
    if p["tests"]:
        pp, pw = pill(x, y, f"{p['tests']} tests passing", C["gr"], 11.5, 10, 26)
        b += pp
        x += pw + 8
    for s in p["stack"][:3]:
        pp, pw = pill(x, y, s, C["dim"], 11, 9, 26, filled=False)
        if x + pw > w - 20:
            break
        b += pp.replace(C["dim"], C["mut"])
        x += pw + 6
    b += text(26, h - 16, "github.com/" + USER + "/" + p["repo"], 11, C["dim"], 400, True)
    b += f'<rect x="{w-20}" y="{h-30}" width="0" height="0"/>'
    b += glyph("arrow", w - 44, h - 34, 18, col, 2.2)
    return svg(w, h, b, f"{p['name']}: {p['type']}. {p['desc']}" + (f" {p['tests']} tests passing." if p["tests"] else ""))


def small(p):
    w, h = 290, 132
    col = C[p["color"]]
    b = panel(w, h, 14) + f'<rect x="1" y="1" width="{w-2}" height="3" rx="1.5" fill="{col}"/>'
    b += f'<circle cx="34" cy="38" r="16" fill="{col}" fill-opacity=".14" stroke="{col}" stroke-opacity=".6"/>' + glyph(p["icon"], 24, 28, 20, col, 1.7)
    b += text(60, 36, p["name"], 16, C["ink"], 700) + text(60, 53, p["type"], 10.5, C["mut"], 400, True)
    for i, ln in enumerate(wrap(p["desc"], 40, 2)):
        b += text(18, 84 + i * 16, ln, 12, C["mut"], 400)
    b += text(18, h - 12, "/" + p["repo"], 10, C["dim"], 400, True)
    if p["tests"]:
        b += text(w - 16, h - 12, f"{p['tests']} tests", 10.5, C["gr"], 600, True, "end")
    return svg(w, h, b, f"{p['name']}: {p['desc']}")


def tests():
    rows = sorted([p for p in PROJECTS if p["tests"]], key=lambda p: -p["tests"])
    tot = sum(p["tests"] for p in rows)
    h = 132 + len(rows) * 30
    b = panel(900, h) + text(36, 38, "// engineering proof", 13, C["gr"], 600, True)
    b += text(36, 90, f"{tot:,}", 52, C["ink"], 800) + text(36 + len(f"{tot:,}") * 31 + 14, 90, f"automated tests passing across {len(rows)} projects", 15, C["mut"], 400, True)
    mx = rows[0]["tests"]
    for i, p in enumerate(rows):
        y = 112 + i * 30
        col = C[p["color"]]
        wbar = max(8, 560 * p["tests"] / mx)
        b += text(36, y + 15, p["name"], 13, C["ink"], 600) + f'<rect x="200" y="{y+3}" width="560" height="16" rx="8" fill="{C["panel2"]}"/>'
        b += (f'<rect x="200" y="{y+3}" width="0" height="16" rx="8" fill="{col}"><animate attributeName="width" from="0" to="{wbar:.0f}" dur="1.1s" begin="{i*0.12:.2f}s" fill="freeze"/></rect>')
        b += text(780, y + 16, f"{p['tests']:,}", 14, col, 700, True)
    return svg(900, h, b, f"{tot:,} automated tests passing: " + ", ".join(f"{p['name']} {p['tests']}" for p in rows))


CERTS = [("CEH", "Certified Ethical Hacker, EC-Council", "2026", "cy"), ("", "Google Cybersecurity Professional Certificate", "2025", "bl"),
         ("", "API Security Certified Associate, Wallarm", "2026", "pk"), ("", "Palo Alto Networks: Cybersecurity, Network, Cloud Security, SecOps", "2026", "og"),
         ("", "AWS Academy Graduate: Cloud Security Foundations", "2026", "am"), ("", "IBM SkillsBuild: Cybersecurity Fundamentals", "2026", "bl"),
         ("", "Cisco: Networking Basics, Introduction to Cybersecurity", "2025", "cy"), ("", "EC-Council CodeRed: Wireshark, SQL Injection Attacks", "2025", "gr"),
         ("", "APIsec University: API Security Fundamentals", "2025", "pk")]


def certs():
    h = 356
    b = panel(900, h) + text(36, 38, "// certifications", 13, C["am"], 600, True)
    b += (f'<path d="M110 70l62 24v50c0 38-26 62-62 80-36-18-62-42-62-80V94z" fill="{C["panel2"]}" stroke="{C["cy"]}" stroke-width="2"/>'
          f'<path d="M110 70l62 24v50c0 38-26 62-62 80z" fill="{C["cy"]}" fill-opacity=".08"/>'
          + text(110, 150, "CEH", 34, C["cy"], 800, False, "middle") + text(110, 176, "EC-Council", 12, C["mut"], 400, True, "middle")
          + text(110, 262, "20", 54, C["ink"], 800, False, "middle") + text(110, 288, "certificates in total", 12, C["mut"], 400, True, "middle"))
    for i, (_, name, yr, ck) in enumerate(CERTS):
        y = 62 + i * 29
        col = C[ck]
        b += (f'<g><rect x="230" y="{y}" width="634" height="25" rx="7" fill="{C["panel2"]}"/><rect x="230" y="{y}" width="3" height="25" rx="1.5" fill="{col}"/>'
              + text(246, y + 17, name, 13, C["ink"], 500 if i else 700) + text(850, y + 17, yr, 12, col, 600, True, "end")
              + f'<animate attributeName="opacity" from="0" to="1" dur=".4s" begin="{i*0.1:.1f}s" fill="freeze"/></g>')
    b += text(230, 342, "Plus job simulations from Mastercard, Tata and Deloitte. Full list on Credly.", 11.5, C["dim"], 400, True)
    return svg(900, h, b, "20 certificates, including Certified Ethical Hacker (CEH) 2026 and the Google Cybersecurity Professional Certificate 2025")


def experience():
    nodes = [("2025", "Deloitte", "Cyber job simulation: analysis tasks in a simulated enterprise", "pk"),
             ("2025", "Tata Group", "Cybersecurity analyst simulation: 4 identity and access management tasks", "bl"),
             ("2026", "Mastercard", "Cybersecurity simulation: phishing email design and analysis", "og"),
             ("Ongoing", "Bug bounty", "Independent vulnerability research on HackerOne, Bugcrowd and Intigriti", "gr")]
    b = panel(900, 250) + text(36, 38, "// experience", 13, C["pk"], 600, True)
    b += f'<rect x="60" y="92" width="780" height="2" fill="{C["edge"]}"/><rect x="60" y="92" width="0" height="2" fill="{C["cy"]}"><animate attributeName="width" from="0" to="780" dur="2s" fill="freeze"/></rect>'
    for i, (when, who, what, ck) in enumerate(nodes):
        x = 36 + i * 210
        col = C[ck]
        b += f'<circle cx="{x+24}" cy="93" r="8" fill="{C["bg"]}" stroke="{col}" stroke-width="3"/>'
        if i == 3:
            b += f'<circle cx="{x+24}" cy="93" r="8" fill="{col}" opacity=".5"><animate attributeName="r" values="8;18;8" dur="2.4s" repeatCount="indefinite"/><animate attributeName="opacity" values=".5;0;.5" dur="2.4s" repeatCount="indefinite"/></circle>'
        b += text(x + 12, 68, when, 12, col, 700, True) + text(x + 12, 128, who, 17, C["ink"], 700)
        for j, ln in enumerate(wrap(what, 27, 4)):
            b += text(x + 12, 150 + j * 17, ln, 12, C["mut"], 400)
    b += text(36, 232, "Also: Cryptnite CTF (Manipal Institute of Technology, Bengaluru, with SentinelOne).", 11.5, C["dim"], 400, True)
    return svg(900, 250, b, "Experience: Deloitte 2025, Tata Group 2025, Mastercard 2026 job simulations, and ongoing bug bounty research.")


def footer():
    b = panel(900, 120, 18)
    for k, (col, dy, dur) in enumerate(((C["cy"], 0, 9), (C["vi"], 8, 12), (C["pk"], 16, 15))):
        path = "M0 98 " + "".join(f"q 75 {-18 + k*4} 150 0 t 150 0 " for _ in range(14))
        b += f'<path d="{path}V120H0z" fill="{col}" fill-opacity=".16" transform="translate(0 {dy})"><animateTransform attributeName="transform" type="translate" from="0 {dy}" to="-300 {dy}" dur="{dur}s" repeatCount="indefinite"/></path>'
    b += text(450, 52, "Manish Jaju", 24, C["ink"], 800, False, "middle")
    b += text(450, 76, "© 2026 · m524security · Bengaluru, India", 12.5, C["mut"], 400, True, "middle")
    return svg(900, 120, b, "Manish Jaju, 2026. m524security. Bengaluru, India.")


HEADS = [("about", "About", "// who I am", "cy"), ("stats", "Live stats", "// numbers straight from GitHub", "vi"), ("stack", "Tech stack", "// what I build with", "og"),
         ("projects", "Featured projects", "// six I built end to end", "pk"), ("more", "More repositories", "// smaller tools and skills", "gr"),
         ("proof", "Engineering proof", "// tests, not claims", "gr"), ("certs", "Certifications", "// credentials", "am"),
         ("experience", "Experience", "// simulations and bug bounty", "pk"), ("connect", "Connect", "// let's talk", "cy")]


def readme():
    big = [p for p in PROJECTS if p["featured"]]
    sm = [p for p in PROJECTS if not p["featured"]]
    img = lambda f, alt, w="100%": f'<img src="assets/{f}" width="{w}" alt="{alt}">'
    link = lambda href, f, alt: f'<a href="{href}">{img(f, alt, 156)}</a>'
    r = [f'<div align="center">\n\n{img("banner.svg", "Manish Jaju, cybersecurity researcher and Python tool builder, Bengaluru")}\n\n'
         + link(PORTFOLIO, "buttons/portfolio.svg", "Portfolio") + " "
         + link("https://linkedin.com/in/" + USER, "buttons/linkedin.svg", "LinkedIn") + " "
         + link("https://www.credly.com/users/" + USER, "buttons/credly.svg", "Credly") + " "
         + link("mailto:m524security@gmail.com", "buttons/email.svg", "Email") + " "
         + link(PORTFOLIO + "/assets/Manish-Jaju-Resume.pdf", "buttons/resume.svg", "Resume (PDF)")
         + f'\n\n{img("status.svg", "Open to internships and entry-level security roles")}\n\n</div>\n']
    head = lambda k: img("headings/%s.svg" % k, next(h[1] for h in HEADS if h[0] == k))
    r.append(head("about") + "\n\nI'm a B.Tech student in Computer Science and Engineering (Cybersecurity) at Dayananda Sagar University in Bengaluru, graduating in 2027, and I'm CEH certified. I work on both sides of security: penetration testing, red teaming, web and API security, vulnerability management and threat detection.\n\n"
             "I build my own tools in Python, research vulnerabilities on **HackerOne**, **Bugcrowd** and **Intigriti**, and work on AI-assisted penetration testing and LLM fine-tuning. Everything I build, with recordings and small demos you can try in the browser, is on my **[portfolio](" + PORTFOLIO + ")**.\n")
    r.append(head("stats") + f'\n\n{img("stats.svg", "GitHub stats")}\n\n{img("contrib.svg", "Contribution map")}\n\n{img("languages.svg", "Languages")}\n')
    r.append(head("stack") + f'\n\n{img("stack.svg", "Tech stack")}\n')
    r.append(head("projects") + f'\n\n{img("lifecycle.svg", "Project map")}\n\n<div align="center">\n\n'
             + "\n".join(f'<a href="https://github.com/{USER}/{p["repo"]}"><img src="assets/projects/{p["slug"]}.svg" width="410" alt="{p["name"]}: {p["type"]}"></a>' for p in big) + "\n\n</div>\n")
    r.append(head("more") + '\n\n<div align="center">\n\n'
             + "\n".join(f'<a href="https://github.com/{USER}/{p["repo"]}"><img src="assets/projects/{p["slug"]}.svg" width="270" alt="{p["name"]}: {p["desc"]}"></a>' for p in sm) + "\n\n</div>\n")
    r.append(head("proof") + f'\n\n{img("tests.svg", "Passing tests by project")}\n')
    r.append(head("certs") + f'\n\n{img("certifications.svg", "Certifications")}\n\nCourses from Palo Alto Networks, Cisco, IBM SkillsBuild and AWS Academy, plus job simulations from Mastercard, Tata and Deloitte. [See everything on Credly](https://www.credly.com/users/{USER}).\n')
    r.append(head("experience") + f'\n\n{img("experience.svg", "Experience timeline")}\n')
    r.append(head("connect") + f"\n\nI'm looking for **internships and entry-level security roles**. Email me at [m524security@gmail.com](mailto:m524security@gmail.com), message me on [LinkedIn](https://linkedin.com/in/{USER}), or open my [portfolio]({PORTFOLIO}).\n\n{img('footer.svg', 'Manish Jaju, 2026')}\n")
    return "\n".join(r)


def main():
    put("banner.svg", banner())
    put("status.svg", status())
    put("buttons/portfolio.svg", button("Portfolio", "live demos", C["cy"], "g", g="globe", primary=True))
    put("buttons/linkedin.svg", button("LinkedIn", "connect", C["bl"], "in"))
    put("buttons/credly.svg", button("Credly", "certificates", C["og"], "logo", slug="credly"))
    put("buttons/email.svg", button("Email", "get in touch", C["pk"], "logo", slug="gmail"))
    put("buttons/resume.svg", button("Resume", "PDF download", C["gr"], "g", g="file"))
    for k, t, c, col in HEADS:
        put(f"headings/{k}.svg", heading(t, c, C[col]))
    put("stack.svg", stack())
    put("lifecycle.svg", lifecycle())
    for p in PROJECTS:
        put(f"projects/{p['slug']}.svg", card(p) if p["featured"] else small(p))
    put("tests.svg", tests())
    put("certifications.svg", certs())
    put("experience.svg", experience())
    put("footer.svg", footer())
    (ROOT / "README.md").write_text(readme(), encoding="utf-8")
    print("built")


if __name__ == "__main__":
    main()
