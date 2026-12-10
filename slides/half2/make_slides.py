"""Render the Half 2 slide images (PNG, 3200 px wide) with headless Chrome.

Usage: python3 slides/half2/make_slides.py
"""
import os, re, subprocess, tempfile

OUT = os.path.dirname(os.path.abspath(__file__))
SRC = tempfile.mkdtemp()
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"

CSS = """
*{box-sizing:border-box}
html,body{margin:0;background:#fff}
body{width:1600px;font-family:"Avenir Next","Helvetica Neue",Arial,sans-serif;color:#1f2a3a;-webkit-font-smoothing:antialiased}
.frame{width:1600px;padding:40px 48px;display:flex;flex-direction:column;gap:22px;border:2px solid #e2e6ed}
.lead{font-size:30px;font-weight:700;color:#253246;letter-spacing:-.01em;line-height:1.2}
.lead em{font-style:normal;color:#3f86ea}
table{border-collapse:collapse;width:100%;font-size:21px}
th{background:#253246;color:#fff;font-weight:600;text-align:left;padding:11px 16px}
td{padding:10px 16px;border-bottom:1px solid #e2e6ed;vertical-align:middle}
tbody tr:nth-child(even) td{background:#f5f7fa}
td.h{font-weight:700;color:#253246}
.m{font-family:"SF Mono",Menlo,monospace;font-size:.92em}
.b{color:#3f86ea;font-weight:700}
.red{color:#d43a3a;font-weight:700}
.green{color:#1f9d55;font-weight:700}
.cap{font-size:20px;font-weight:600;color:#253246;margin:0 0 10px}
.cap span{color:#3f86ea}
.row{display:flex;gap:28px;align-items:stretch}
.col{flex:1;min-width:0;display:flex;flex-direction:column}
.box{border-radius:10px;padding:16px 20px;background:#f5f7fa;border-left:6px solid #3f86ea;font-size:20px;line-height:1.35}
.box>div{display:block}
.box b{display:block;color:#253246;font-size:21px;margin-bottom:2px}
.box.navy{background:#253246;color:#fff;border-left-color:#3f86ea}
.box.navy b{color:#fff}
.ok,.no{display:inline-flex;align-items:center;justify-content:center;width:30px;height:30px;border-radius:50%;color:#fff;font-weight:700;font-size:18px}
.ok{background:#1f9d55}.no{background:#d43a3a}
.eaves td:last-child,.eaves th:last-child{background:#fdeeee}
.eaves th:last-child{background:#7a2b2b}
"""

def page(name, body):
    html = f"<!DOCTYPE html><html><head><meta charset='utf-8'><style>{CSS}</style></head><body><div class='frame'>{body}</div><script>document.body.dataset.h=Math.ceil(document.querySelector('.frame').getBoundingClientRect().height)</script></body></html>"
    p = os.path.join(SRC, name + ".html")
    open(p, "w").write(html)
    png = os.path.join(OUT, name + ".png")
    dom = subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--window-size=1600,1400", "--dump-dom", "file://" + p],
                         capture_output=True, text=True, check=True).stdout
    h = int(re.search(r'data-h="(\d+)"', dom).group(1))
    subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars",
                    "--force-device-scale-factor=2", f"--window-size=1600,{h}",
                    f"--screenshot={png}", "file://" + p],
                   check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    print("wrote", png)

OK = "<span class='ok'>✓</span>"
NO = "<span class='no'>✗</span>"

# 1. SAE
page("1-sae", f"""
<div class='lead'>Diffie–Hellman with small numbers: both sides reach <em>18</em>, and the secrets are never sent</div>
<table class='eaves'>
<thead><tr><th>Step</th><th>Phone (secret a = 4)</th><th>Router (secret b = 3)</th><th>Eavesdropper sees</th></tr></thead>
<tbody>
<tr><td class='h'>1. Public start</td><td class='m'>5 and 23</td><td class='m'>5 and 23</td><td class='m'>5 and 23</td></tr>
<tr><td class='h'>2. Pick a secret</td><td class='m'>4 (never sent)</td><td class='m'>3 (never sent)</td><td>—</td></tr>
<tr><td class='h'>3. Mix and send</td><td class='m'>5⁴ = 625 → mod 23 = <span class='b'>4</span></td><td class='m'>5³ = 125 → mod 23 = <span class='b'>10</span></td><td class='m'><b>4</b> and <b>10</b></td></tr>
<tr><td class='h'>4. Receive</td><td class='m'>gets 10 (really 5³)</td><td class='m'>gets 4 (really 5⁴)</td><td>—</td></tr>
<tr><td class='h'>5. Raise to own secret</td><td class='m'>10⁴ = 10,000 → mod 23 = <span class='b'>18</span></td><td class='m'>4³ = 64 → mod 23 = <span class='b'>18</span></td><td class='red'>Can't: has no secret</td></tr>
<tr><td class='h'>Why they match</td><td class='m'>(5³)⁴ = 5¹²</td><td class='m'>(5⁴)³ = 5¹²</td><td>—</td></tr>
</tbody></table>
<div class='row'>
<div class='box col'><div><b>Only the mixes travel</b>4 and 10 go over the air. The secrets 4 and 3 never do.</div></div>
<div class='box col'><div><b>Can't be un-mixed</b>Finding the secret from 5<sup>?</sup> mod 23 is easy here, impossible with real 77-digit numbers.</div></div>
<div class='box navy col'><div><b>SAE's twist</b>The starting point is made from the password. Wrong password → wrong result → rejected.</div></div>
</div>
""")

# 2. Dragonblood
clue1 = [("fluffy",1,0),("sunshine",3,1),("dragon",2,0),("letmein",1,0),("tiger",3,1),("hello",1,0),("pizza",2,0),("matrix",3,1)]
clue2 = [("sunshine",1,1),("tiger",2,0),("matrix",4,0)]
rows = lambda data: "".join(f"<tr><td class='m'>{p}</td><td class='m'>{t}</td><td>{OK if k else NO}</td></tr>" for p,t,k in data)
page("2-dragonblood", f"""
<div class='lead'>Password partitioning: every fake device address is a new clue that <em>rules out guesses offline</em></div>
<div class='row' style='flex:1'>
<div class='col'><p class='cap'>Clue 1: fake address A, router took <span>3 tries</span></p>
<table style='font-size:19px'><thead><tr><th>Password</th><th>Tries</th><th>Possible?</th></tr></thead><tbody>{rows(clue1)}</tbody></table></div>
<div class='col'><p class='cap'>Clue 2: fake address B, router took <span>1 try</span></p>
<table style='font-size:19px'><thead><tr><th>Password</th><th>Tries</th><th>Possible?</th></tr></thead><tbody>{rows(clue2)}</tbody></table>
<div class='box navy' style='margin-top:22px'><b>Found it: sunshine</b>2 clues took 8 candidates down to 1. A real dictionary needs a few dozen clues.</div></div>
<div class='col'><p class='cap'>Dragonblood's other attacks</p>
<table style='font-size:19px'><thead><tr><th>Attack</th><th>What it abused</th></tr></thead><tbody>
<tr><td class='h'>Timing / memory leak</td><td>The code, not the math</td></tr>
<tr><td class='h'>Downgrade to WPA2</td><td>Backward compatibility</td></tr>
<tr><td class='h'>Weaker curve</td><td>Unprotected negotiation</td></tr>
<tr><td class='h'>Denial of service</td><td>Expensive math + a weak defense</td></tr>
</tbody></table>
<div class='box' style='margin-top:22px'><b>None broke SAE's math</b>They attacked everything around it.</div></div>
</div>
""")

# 3. H2E
def tries(n):
    cells = "".join("<span style='display:inline-block;width:46px;height:34px;border-radius:6px;margin-right:6px;background:#e2e6ed;color:#8a94a6;text-align:center;line-height:34px;font-weight:700'>✗</span>" for _ in range(n-1))
    cells += "<span style='display:inline-block;width:46px;height:34px;border-radius:6px;margin-right:6px;background:#3f86ea;color:#fff;text-align:center;line-height:34px;font-weight:700'>✓</span>"
    return cells
def bar(units, color):
    return f"<div style='height:16px;border-radius:8px;background:{color};width:{units*25}%'></div>"
hp = "".join(f"<tr><td class='m'>{p}</td><td>{tries(n)}</td><td style='width:38%'>{bar(n,'#d43a3a')}</td></tr>" for p,n in [("fluffy",1),("dragon",2),("sunshine",3),("matrix",4)])
chip = lambda t: f"<span style='display:inline-block;padding:4px 10px;border-radius:6px;background:#e8f0fd;color:#253246;font-size:16px;font-weight:600;margin-right:4px'>{t}</span>"
steps = chip("hash") + "→ " + chip("formula") + "→ " + chip("pick")
h2 = "".join(f"<tr><td class='m'>{p}</td><td>{steps}</td><td style='width:30%'>{bar(3.2,'#1f9d55')}</td></tr>" for p in ["fluffy","dragon","sunshine","matrix"])
arrow = "<div style='align-self:center;font-size:30px;color:#8a94a6'>→</div>"
page("3-h2e", f"""
<div class='lead'>H2E replaces the search with a formula, so <em>every password takes the same time</em></div>
<div class='row'>
<div class='col'><p class='cap'>Hunting and pecking: <span style='color:#d43a3a'>tries depend on the password</span></p>
<table style='font-size:19px'><thead><tr><th>Password</th><th>Tries until on the curve</th><th>Time</th></tr></thead><tbody>{hp}</tbody></table></div>
<div class='col'><p class='cap'>H2E: <span style='color:#1f9d55'>same steps every time</span> (required in Wi-Fi 7)</p>
<table style='font-size:19px'><thead><tr><th>Password</th><th>Steps</th><th>Time</th></tr></thead><tbody>{h2}</tbody></table></div>
</div>
<div class='row' style='gap:14px'>
<div class='box col'><b>2019: Dragonblood</b>Timing leaked the try count</div>{arrow}
<div class='box col'><b>Fix: H2E</b>One formula (SSWU) that always lands on the curve</div>{arrow}
<div class='box col' style='border-left-color:#d43a3a'><b>2023: Dragondoom</b>Some real H2E code still leaked</div>{arrow}
<div class='box navy col'><b>Lesson</b>Prove the code is safe too: formally verified code</div>
</div>
""")

# 4. Beacon protection
env = lambda tag_ok: ("<div style='display:flex;flex:none;border-radius:8px;overflow:hidden;border:2px solid #253246;font-size:19px'>"
    "<div style='padding:10px 14px;background:#fff;white-space:nowrap'>Beacon</div>"
    + (f"<div style='padding:10px 14px;background:#1f9d55;color:#fff;font-weight:700;white-space:nowrap'>valid tag ✓</div>" if tag_ok
       else f"<div style='padding:10px 14px;background:#d43a3a;color:#fff;font-weight:700;white-space:nowrap'>bad tag ✗</div>")
    + "</div>")
node = lambda t, bg="#253246": f"<div style='padding:14px 18px;border-radius:10px;background:{bg};color:#fff;font-weight:700;font-size:20px;white-space:nowrap'>{t}</div>"
ar = "<div style='font-size:28px;color:#8a94a6'>→</div>"
flow = lambda a, ok, verdict, vcol: f"<div style='display:flex;align-items:center;gap:14px'><div style='width:170px;display:flex'>{a}</div>{ar}{env(ok)}{ar}{node(verdict, vcol)}</div>"
page("4-beacon-protection", f"""
<div class='lead'>Beacon protection: beacons stay readable, but <em>fakes get caught</em></div>
<div class='row' style='flex:1'>
<div class='col' style='flex:1.4;gap:30px'>
<p class='cap' style='margin:0'>Your phone checks every beacon's tag with the beacon key (BIGTK) it got when it joined</p>
{flow(node('Real router','#3f86ea'), True, 'Phone: accept', '#1f9d55')}
{flow(node('Fake AP','#d43a3a'), False, 'Phone: ignore', '#d43a3a')}
<div class='box'><div><b>Before Wi-Fi 7</b>Beacons had no tag at all, so a phone had to trust every beacon it heard.</div></div>
</div>
<div class='col'>
<table style='font-size:20px'><thead><tr><th></th><th>Before</th><th>Wi-Fi 7</th></tr></thead><tbody>
<tr><td class='h'>Readable</td><td>Yes</td><td>Yes</td></tr>
<tr><td class='h'>Fakeable</td><td class='red'>Yes</td><td class='green'>No*</td></tr>
<tr><td class='h'>How</td><td>Nothing checks them</td><td>Tag made with the beacon key</td></tr>
<tr><td class='h'>Replays</td><td class='red'>Possible</td><td class='green'>Blocked by a counter</td></tr>
</tbody></table>
<div class='box' style='margin-top:20px'><b>*The limit</b>Only devices that already joined hold the beacon key. Before joining, a fake can't be spotted.</div>
</div>
</div>
""")

# 5. Multi-link
fr = lambda pn: f"<span style='display:inline-block;padding:8px 12px;border-radius:6px;background:#fff;border:2px solid #3f86ea;font-family:SF Mono,Menlo,monospace;font-size:18px;margin-right:8px'>PN {pn}</span>"
lane = lambda band, pns, gk: (f"<div style='display:flex;align-items:center;gap:14px;background:#f5f7fa;border-radius:10px;padding:14px 16px'>"
    f"<div style='width:110px;font-weight:700;color:#253246;font-size:20px'>{band}</div>"
    f"<div style='flex:1'>{''.join(fr(p) for p in pns)}</div>"
    f"<div style='font-size:16px;font-weight:600;color:#253246;background:#e8f0fd;border-radius:6px;padding:6px 10px'>own group key</div></div>")
page("5-multi-link", f"""
<div class='lead'>Multi-link: one traffic key across every band, so <em>packet numbers must never repeat</em></div>
<div class='row' style='flex:1'>
<div class='col' style='flex:1.3;gap:16px'>
<div style='display:flex;align-items:center;gap:14px'>{node('Phone','#253246')}<div style='flex:1;text-align:center;padding:10px;border-radius:10px;background:#3f86ea;color:#fff;font-weight:700;font-size:20px'>One shared traffic key (PTK) for all bands</div>{node('Access point','#253246')}</div>
{lane('5 GHz', [101,102,105], 'GTK')}
{lane('6 GHz', [103,104,106], 'GTK')}
<p class='cap' style='margin:0;color:#1f9d55'>Every packet number is used once, across both bands</p>
</div>
<div class='col' style='gap:20px'>
<table style='font-size:20px'><thead><tr><th>Item</th><th>Detail</th></tr></thead><tbody>
<tr><td class='h'>Traffic key</td><td>One, shared across bands</td></tr>
<tr><td class='h'>Group keys</td><td>Separate for each band</td></tr>
<tr><td class='h'>Rule</td><td>Key + packet number never repeat</td></tr>
</tbody></table>
<div class='box' style='border-left-color:#d43a3a'><b>If both bands sent PN 105</b>Same key, same number: identical scrambling, so contents leak and tags can be forged.</div>
</div>
</div>
""")
