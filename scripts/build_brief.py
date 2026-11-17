"""Build docs/index.html (the interactive brief) from the data files and the figure."""
import base64, html, json, pathlib, sys
import pandas as pd

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from bra_model.model import load_path, DLF

E = html.escape
ev = pd.read_csv(ROOT / "data" / "evidence_materials_map.csv").fillna("")
acc = pd.read_csv(ROOT / "data" / "paper_access_status.csv").fillna("")
ff = pd.read_csv(ROOT / "data" / "fulltext_findings.csv").fillna("")
N = json.loads((ROOT / "data" / "headline_numbers.json").read_text())
CONF = json.loads((ROOT / "data" / "confidence.json").read_text())
sp_path = ROOT / "data" / "specialist_summary.json"
SPEC = json.loads(sp_path.read_text(encoding="utf-8")) if sp_path.exists() else []
img = base64.b64encode((ROOT / "figures" / "fig_load_path_model.png").read_bytes()).decode()

def ev_row(r):
    full = str(r.what_was_read).startswith("full")
    return (f"<tr data-c='{E(r.component)}' data-f='{int(full)}'><td>{E(r.component)}</td>"
            f"<td><a href='https://doi.org/{E(r.doi)}' target='_blank' rel='noopener'>{E(r.reference)}</a></td><td>{E(r.evidence_type)}</td>"
            f"<td>{E(r.finding)}</td><td>{E(r.design_implication)}</td><td class='{'full' if full else 'muted'}'>{E(r.what_was_read)}</td></tr>")
ev_rows = "".join(ev_row(r) for r in ev.itertuples())
comps = sorted(ev.component.unique())
btns = "".join(f"<button onclick=\"filt('{E(c)}')\">{E(c)}</button>" for c in comps)

order = {"free to download in a browser": 0, "paywalled": 1, "not attempted": 2, "full text obtained": 3}
acc = acc.assign(_o=acc.status.map(order)).sort_values(["_o", "priority", "year"])
cls = {"full text obtained": "ok", "free to download in a browser": "warn", "paywalled": "bad", "not attempted": "muted"}
acc_rows = "".join(
    f"<tr data-s='{E(r.status)}'><td><span class='pill {cls[r.status]}'>{E(r.status)}</span></td><td>{E(str(r.first_author))} {E(str(r.year)).split('.')[0]}</td>"
    f"<td><a href='{E(r.link)}' target='_blank' rel='noopener'>{E(r.title)}</a></td><td>{'high' if r.priority == 1 else ''}</td><td>{E(r.why_it_matters or r.note)}</td></tr>"
    for r in acc.itertuples())
cnt = acc.status.value_counts().to_dict()
lvl = {"High": "ok", "Moderate": "warn", "Low": "bad"}
conf_rows = "".join(
    f"<tr><td>{E(c['question'])}</td><td><span class='pill {lvl.get(c['level'], 'muted')}'>{E(c['level'])}{(' · about ' + str(c['pct']) + '%') if c['pct'] else ''}</span></td><td>{E(c['why'])}</td><td>{E(c['raise_by'])}</td></tr>"
    for c in CONF)
def claim_row(c):
    return f"<tr><td>{E(c['specialist'])}</td><td>{E(c['claim'])}</td><td>{E(c['source'])}</td><td class='{'full' if c['read'] == 'full' else 'muted'}'>{E(c['read'])}</td></tr>"
spec_cards = "".join(f"<div class='card'><b>{E(x['name'])}</b><p>{E(x['headline'])}</p></div>" for x in SPEC)
spec_claims = "".join(claim_row(c) for x in SPEC for c in x.get("claims", []))
spec_nav = '<a href="#specialists">Specialists</a>' if SPEC else ""
spec_html = (f"<section id='specialists'><h2>Specialist reviews</h2><p>Six specialist reviewers checked the model and the designs against literature they could retrieve. Each headline below is the reviewer's own summary; the table lists their most decision-relevant checked claims and how much of each source they read.</p><div class='three'>{spec_cards}</div>"
             f"<table style='margin-top:14px'><thead><tr><th>Specialist</th><th>Claim</th><th>Source</th><th>Read</th></tr></thead><tbody>{spec_claims}</tbody></table></section>") if SPEC else ""
n_full = int(ev.what_was_read.astype(str).str.startswith("full").sum())

page = f"""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Breast support from first principles: R&amp;D brief 03</title>
<style>
:root{{--ink:#1d2430;--mut:#6b7380;--acc:#d95f02;--blu:#2f5f95;--bg:#fbfaf7}}
body{{font-family:system-ui,-apple-system,Segoe UI,Roboto,sans-serif;color:var(--ink);background:var(--bg);margin:0;line-height:1.5}}
header{{background:#1d2430;color:#fff;padding:36px 6vw}} header h1{{margin:0 0 6px;font-size:30px}} header p{{margin:0;color:#c9cfd8;max-width:900px}}
nav{{position:sticky;top:0;background:#fff;border-bottom:1px solid #e5e2da;padding:8px 6vw;z-index:5}} nav a{{margin-right:16px;color:var(--ink);text-decoration:none;font-size:14px}}
section{{padding:26px 6vw;max-width:1250px}} h2{{border-left:5px solid var(--acc);padding-left:10px}}
.grid{{display:grid;grid-template-columns:minmax(280px,380px) 1fr;gap:28px}} @media(max-width:800px){{.grid{{grid-template-columns:1fr}}}}
.ctrl label{{display:block;font-size:13px;margin-top:10px}} .ctrl input[type=range]{{width:100%}} .ctrl select{{width:100%;padding:4px}}
.val{{float:right;font-weight:600}} .cards{{display:grid;grid-template-columns:repeat(auto-fill,minmax(170px,1fr));gap:12px}}
.card{{background:#fff;border:1px solid #e5e2da;border-radius:8px;padding:12px}} .card .k{{font-size:12px;color:var(--mut)}} .card .v{{font-size:22px;font-weight:700}}
.card.ok{{border-left:6px solid #2f5f95}} .card.warn{{border-left:6px solid #e0a100}} .card.bad{{border-left:6px solid #b3261e}}
table{{border-collapse:collapse;width:100%;font-size:13px;background:#fff}} td,th{{border-bottom:1px solid #eee;padding:6px 8px;vertical-align:top;text-align:left}} th{{background:#f1efe9}}
.muted{{color:var(--mut);font-size:12px}} .full{{color:#2f5f95;font-weight:600;font-size:12px}}
button{{margin:2px;padding:4px 10px;border:1px solid #ccc;background:#fff;border-radius:14px;cursor:pointer}}
.note{{background:#fff4e8;border:1px solid #f3d2ad;padding:10px 14px;border-radius:6px;font-size:14px}}
.pill{{padding:2px 8px;border-radius:10px;font-size:11px;white-space:nowrap}} .pill.ok{{background:#dbe7f5}} .pill.warn{{background:#fdebc8}} .pill.bad{{background:#f7d9d6}} .pill.muted{{background:#eee}}
img{{max-width:100%}} svg text{{font-size:12px}} .three{{display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:14px}}
</style></head><body>
<header><h1>Breast support from first principles</h1>
<p>R&amp;D brief 03. Load-path model v2, confidence assessment, evidence map, paper-access ledger, design directions, user-needs study. For the plus-size everyday bra programme. Every number traces to a cited study or is marked as an assumption.</p></header>
<nav><a href="#explorer">Load explorer</a><a href="#findings">Findings</a><a href="#confidence">Confidence</a>{spec_nav}<a href="#changes">What changed</a><a href="#evidence">Evidence</a><a href="#papers">Papers</a><a href="#design">Design directions</a><a href="#study">User study</a><a href="#limits">Limits</a></nav>

<section id="explorer"><h2>Load explorer</h2>
<p>Where does breast weight go, and how hard does it press on skin? The weight is shared between the <b>band</b>, an elastic hoop gripping the ribs, and the <b>straps</b>. Pressure on skin is tension divided by (body radius × contact width). Untick "band is just tight enough" to see what a loose band does.</p>
<div class="grid"><div class="ctrl">
<label>Breast volume per side <span class="val" id="vV"></span><input type="range" id="V" min="200" max="3100" step="50" value="1200"></label>
<label>Underbust circumference <span class="val" id="vU"></span><input type="range" id="U" min="65" max="140" step="1" value="105"></label>
<label>Activity<select id="A"><option value="1">Standing or sitting</option><option value="{DLF['running_high_support']:.4f}" selected>Running, high-support bra (about 1.5 times the weight)</option><option value="{DLF['running_low_support']:.4f}">Running, low-support bra (about 2.5 times)</option></select></label>
<label>Share of load the band is meant to carry <span class="val" id="vS"></span><input type="range" id="S" min="0.1" max="0.95" step="0.05" value="0.85"></label>
<label><input type="checkbox" id="AUTO" checked> Band is just tight enough to carry that share</label>
<label>Tension the band actually applies <span class="val" id="vT"></span><input type="range" id="T" min="0.5" max="25" step="0.5" value="6"></label>
<label>Band width <span class="val" id="vBW"></span><input type="range" id="BW" min="1" max="10" step="0.5" value="4"></label>
<label>Strap width <span class="val" id="vSW"></span><input type="range" id="SW" min="0.6" max="6" step="0.1" value="2.5"></label>
<label>Frame or wire contact width <span class="val" id="vWW"></span><input type="range" id="WW" min="0.3" max="4" step="0.1" value="0.6"></label>
<label>Skin-fabric friction (assumed) <span class="val" id="vMU"></span><input type="range" id="MU" min="0.2" max="0.7" step="0.05" value="0.4"></label>
<label>Rib-cage taper below the band (assumed) <span class="val" id="vTA"></span><input type="range" id="TA" min="-5" max="20" step="1" value="8"></label>
<label>Breast centre of mass to spine (assumed) <span class="val" id="vD"></span><input type="range" id="D" min="0.12" max="0.32" step="0.01" value="0.20"></label>
</div><div>
<div class="cards" id="cards"></div>
<svg id="sch" viewBox="0 0 560 300" width="100%" style="background:#fff;border:1px solid #e5e2da;border-radius:8px;margin-top:14px"></svg>
<p class="muted">Reference marks: about 4.3 kPa (32 mmHg), the classic capillary closing pressure; 9 kPa, a level Coltman et al. (2015) quote from backpack studies as linked to tissue damage over two hours. Card edge: blue below 4.3, amber 4.3 to 9, red above 9 kPa. Neither mark is a validated comfort limit for bras.</p>
</div></div></section>

<section id="findings"><h2>What the model says</h2>
<img src="data:image/png;base64,{img}" alt="Three panels: shoulder pressure against breast volume for four designs; skin pressure against contact width; shoulder pressure against band tension">
<p class="muted"><b>(a)</b> Standing shoulder pressure against breast volume for four strap and band combinations (underbust 100 cm). <b>(b)</b> A 1200 mL-per-side wearer running in a high-support bra with the band carrying 85% needs {N['Treq1200_run']:.1f} N of band tension; the points show that tension delivered through parts of different width. <b>(c)</b> Standing shoulder pressure under a 2.5 cm strap as the band's actual tension falls (underbust 105 cm). Assumed throughout: friction 0.4, taper 8 degrees, shoulder radius 5 cm.</p>
<ol>
<li><b>The load is large.</b> A 1200 mL breast weighs {N['mass1200']:.2f} kg. Both together put {N['F1200_stand']:.0f} N on the bra standing, {N['F1200_runhi']:.0f} N running in a supportive bra and {N['F1200_runlo']:.0f} N in a poor one. Breasts up to 3100 mL ({N['mass3100']:.1f} kg each) were recorded among women with obesity (Steele et al. 2020).</li>
<li><b>A loose band sends the weight to the shoulders.</b> For 1200 mL per side the band needs {N['Treq1200_stand']:.1f} N of tension to carry 85% while standing. At 2 N it carries only {100*N['share_loose2']:.0f}%, and pressure under a 2.5 cm strap rises from {N['strap_tight']:.1f} to {N['strap_loose2']:.1f} kPa.</li>
<li><b>Width is the cheapest lever.</b> With straps carrying 70% of a 1200 mL bust, a 0.8 cm strap gives {N['strap30_0.8']:.0f} kPa, a 2.5 cm strap {N['strap30_2.5']:.1f} kPa and a 4.5 cm strap {N['strap30_4.5']:.1f} kPa. A 0.6 cm wire channel carries {N['ratio_wire_band5']:.0f} times the pressure of a 5 cm band at the same tension.</li>
<li><b>A bra cannot change the torque on the spine by sharing load differently.</b> For 1200 mL per side the forward torque is {N['torque1200']:.1f} N·m at an assumed 20 cm arm; holding the breasts 3 cm closer gives {N['torque1200_17']:.1f} N·m. Lift and compression are the only garment levers.</li>
<li><b>Two body properties are still assumed.</b> Friction and rib-cage taper together move band pressure by {100*N['mu_taper_lo']:.0f}% to +{100*N['mu_taper_hi']:.0f}%.</li>
</ol>
<p><b>Checks against measurements.</b> Strap pressure in D to E cup wearers was 3.2 to 5.8 kPa standing (Coltman et al. 2015); the model gives {N['coltman_lo']:.1f} to {N['coltman_hi']:.1f} kPa for an assumed 500 to 900 mL. One 36C wearer measured 2.2 kPa under the band (Sun et al. 2019), which implies a band tension of roughly {N['sun_T_lo']:.0f} to {N['sun_T_hi']:.0f} N for assumed band widths of 1.5 to 3 cm.</p></section>

<section id="confidence"><h2>How confident are we?</h2>
<p><b>Confident enough to start building prototypes and measuring. Not confident enough to commit tooling, a size range, a price or any health claim.</b> The percentages are judgement, not calculation: how likely each statement is to survive real measurements on the target wearer.</p>
<table><thead><tr><th>Question</th><th>Confidence</th><th>Why</th><th>What would raise it</th></tr></thead><tbody>{conf_rows}</tbody></table>
<p class="note" style="margin-top:12px"><b>The main weakness.</b> Almost everything measured in the papers we have read was measured on B to DD cups. The target wearer starts where that evidence stops.</p></section>
{spec_html}
<section id="changes"><h2>What changed since brief 02</h2>
<ul>
<li>Documents read in full: {N['n_full_docs']:.0f}, up from 13. Ten were supplied by the R&amp;D lead. Findings checked against the paper text: {len(ff)}.</li>
<li>Breast density is now confirmed from the full text (945 kg/m³ from 111,123 measurements, Sanchez et al. 2016) and by an independent MRI study (935 kg/m³, Norris et al. 2022).</li>
<li>An underwire removed 7 to 16% of vertical breast motion and 38% of reported discomfort in C-cup wearers (Chen et al. 2021): real, but modest.</li>
<li>Simulating a bra that stops all breast motion raised the peak lumbar extension moment by 7% in one 34DD wearer (Mills et al. 2025). The target is controlled motion, not zero motion.</li>
<li>Seamless knitted bras pressed below 1 kPa at most points on 75B wearers, but harder than wired bras at the cup base (Zheng et al. 2009). One-step knitted spacer cups matched a foam cup on pressure with lower air resistance (Yu et al. 2022).</li>
<li>Comfort thresholds are not settled: one study applies 2 kPa for clothing pressure (Park et al. 2019), stricter than the 4.3 kPa mark used here.</li>
<li>Earlier corrections stand: Wood et al. 2008 found pain unrelated to bra fit in young women, and the wide strap in Coltman et al. 2015 was about 4.5 cm.</li>
</ul></section>

<section id="evidence"><h2>Evidence map ({len(ev)} studies, {n_full} read in full)</h2>
<p>The last column says how much of each paper was actually read. Entries resting on an abstract or title are leads, not settled findings.</p>
<div><button onclick="filt('')">All</button><button onclick="filtFull()">Read in full</button>{btns}</div>
<table id="evt"><thead><tr><th>Component</th><th>Study</th><th>Evidence</th><th>Finding</th><th>Design implication</th><th>Read</th></tr></thead><tbody>{ev_rows}</tbody></table>
</section>

<section id="papers"><h2>Paper access ({len(acc)} key papers)</h2>
<p>{cnt.get('full text obtained', 0)} obtained in full, {cnt.get('free to download in a browser', 0)} free but needing a manual browser download, {cnt.get('paywalled', 0)} paywalled, {cnt.get('not attempted', 0)} not attempted.</p>
<div><button onclick="pf('')">All</button><button onclick="pf('free to download in a browser')">Free in browser</button><button onclick="pf('paywalled')">Paywalled</button><button onclick="pf('full text obtained')">Obtained</button></div>
<table id="pt"><thead><tr><th>Status</th><th>Author, year</th><th>Title</th><th>Priority</th><th>Why it matters, or note</th></tr></thead><tbody>{acc_rows}</tbody></table>
</section>

<section id="design"><h2>Design directions (hypotheses, not yet built)</h2>
<div class="three">
<div class="card"><b>A. Soft frame</b><p>A flat, 15 to 25 mm wide flexible frame shaped to the breast root, wrapped in spacer fabric. Does the wire's anchoring job over several times the width.</p><p class="muted">Risk: one shape per size will not fit every breast root. First test: pressure film under a wire versus a flat frame on the same wearer.</p></div>
<div class="card"><b>B. Sling and longline band</b><p>A low-stretch sling under and around each breast, anchored into a 6 to 10 cm band that is firm at the top edge and softer below.</p><p class="muted">Risk: a deep band can roll and is warmer. First test: roll and ride-up over a day in three band depths.</p></div>
<div class="card"><b>C. One-piece zoned knit</b><p>A seamless knit with stiff zones for band, sling lines and strap paths, soft zones elsewhere, and a spacer-knit lower cup. Fewest parts, so the best prospect for low cost.</p><p class="muted">Risk: knit elastics relax with wear. First test: stress relaxation of band knits over eight hours.</p></div>
</div>
<p class="note"><b>Reviewers' recommendation (judgement, untested).</b> Six single-pass specialist reviews all recommended a hybrid: B's deep band and sling, built as a zoned knit as in C, with a short semi-rigid insert under the lower cup only in the largest sizes. Their top criticism of the model is the missing moment balance, which is what makes bands ride up. A second review round with literature search stalled and was stopped before producing memos.</p>
<p>Shared principles: band-first load path; every contact wide; replace the wire's function rather than delete it; vertical straps about 4.5 cm wide; lift and hold close; support the outer breast; stay comfortable across one band size of fit error.</p></section>

<section id="study"><h2>User-needs study (protocol, not yet fielded)</h2>
<ol><li><b>Survey</b>, about 300 respondents: pain body-map, fit history, feature preferences (Kano), price sensitivity (Van Westendorp), optional guided self-measurement.</li>
<li><b>Interviews</b>, 15 to 25: best and worst bra, buying journey, fitting-room experience.</li>
<li><b>Fit-lab pilot</b>, 8 to 12 wearers: pressure sensors under strap, band and frame ends, plus an inline strap load cell. This measures real load sharing and calibrates the model.</li></ol>
<p class="muted">Body measurements and pain reports are sensitive data: consent, no photographs, anonymous IDs, and independent ethics review before publication.</p></section>

<section id="limits"><h2>Limits</h2><ol>
<li>The model is quasi-static. Running enters only as a load factor from group means with large spread (McGhee et al. 2013, abstract only). Model checks compare against wearers at or below about 800 mL per side.</li>
<li>Assumed, not measured: friction 0.4, taper 8 degrees, shoulder radius 5 cm, strap angle 10 degrees, spinal arm 20 cm. Pressure is averaged over the contact width; real pressure peaks at edges and wire ends.</li>
<li>No moment balance yet, so band tipping and riding up are not modelled.</li>
<li>{n_full} of {len(ev)} curated studies were read in full. The dynamic load factors still rest on an abstract. No study read comes from an African population.</li>
<li>The specialist reviews were single-pass and had no literature search; their professional judgement is labelled in each memo and has not been checked or tested.</li></ol></section>

<script>
const $=id=>document.getElementById(id), RHO=945, g=9.81;
function col(p){{return p<4.3?'ok':(p<9?'warn':'bad')}}
function upd(){{
 const V=+$('V').value,U=+$('U').value,A=+$('A').value,S=+$('S').value,BW=+$('BW').value,SW=+$('SW').value,WW=+$('WW').value,MU=+$('MU').value,TA=+$('TA').value,D=+$('D').value,auto=$('AUTO').checked;
 const m=RHO*V*1e-6, F=2*m*g*A, a=TA*Math.PI/180, grip=2*Math.PI*(MU*Math.cos(a)+Math.sin(a));
 const wanted=S*F, Treq=wanted/grip; $('T').disabled=auto;
 const Tb=auto?Treq:+$('T').value, Fb=Math.min(wanted,Tb*grip), slips=Tb*grip<wanted-1e-9, Fs=F-Fb;
 const R=U/100/(2*Math.PI), pb=Tb/(R*BW/100)/1e3, pw=Tb/(R*WW/100)/1e3, Ts=(Fs/2)/Math.cos(10*Math.PI/180), ps=Ts/(0.05*SW/100)/1e3, M=2*m*g*D;
 $('vV').textContent=V+' mL';$('vU').textContent=U+' cm';$('vS').textContent=Math.round(S*100)+'%';$('vT').textContent=Tb.toFixed(1)+' N'+(auto?' (auto)':'');
 $('vBW').textContent=BW+' cm';$('vSW').textContent=SW+' cm';$('vWW').textContent=WW+' cm';$('vMU').textContent=MU;$('vTA').textContent=TA+'°';$('vD').textContent=Math.round(D*100)+' cm';
 const c=[['Mass per breast',m.toFixed(2)+' kg',''],['Load on the bra',F.toFixed(1)+' N',''],['Band tension needed',Treq.toFixed(1)+' N',''],
  ['Share the band really carries',Math.round(100*Fb/F)+'%'+(slips?' (band too loose)':''),slips?'bad':''],['Tension in each strap',Ts.toFixed(1)+' N',''],
  ['Band pressure',pb.toFixed(1)+' kPa',col(pb)],['Shoulder pressure under strap',ps.toFixed(1)+' kPa',col(ps)],['Pressure if band tension runs through the frame or wire',pw.toFixed(1)+' kPa',col(pw)],['Forward torque on the spine',M.toFixed(1)+' N·m','']];
 $('cards').innerHTML=c.map(x=>`<div class="card ${{x[2]}}"><div class="k">${{x[0]}}</div><div class="v">${{x[1]}}</div></div>`).join('');
 const sw=Math.max(2,Math.min(26,Ts*1.2)), wf=Math.max(2,Math.min(18,F*0.2)), rx=Math.min(75,30+V/45), ry=Math.min(62,25+V/55);
 $('sch').innerHTML=`<path d="M140 40 Q260 0 380 40 L400 260 Q260 290 120 260 Z" fill="#f4efe6" stroke="#ccc"/>
 <ellipse cx="200" cy="165" rx="${{rx}}" ry="${{ry}}" fill="#f2d4c2" stroke="#b98"/><ellipse cx="320" cy="165" rx="${{rx}}" ry="${{ry}}" fill="#f2d4c2" stroke="#b98"/>
 <line x1="190" y1="30" x2="198" y2="120" stroke="#2f5f95" stroke-width="${{sw}}"/><line x1="330" y1="30" x2="322" y2="120" stroke="#2f5f95" stroke-width="${{sw}}"/>
 <rect x="120" y="222" width="280" height="${{Math.min(60,BW*6)}}" fill="#d95f02" opacity="${{slips?0.4:0.85}}"/>
 <text x="408" y="60" fill="#2f5f95">straps carry ${{Math.round(100*Fs/F)}}%</text><text x="408" y="76" fill="#2f5f95">${{ps.toFixed(1)}} kPa on shoulder</text>
 <text x="408" y="236" fill="#d95f02">band carries ${{Math.round(100*Fb/F)}}%</text><text x="408" y="252" fill="#d95f02">${{pb.toFixed(1)}} kPa on ribs</text>
 <text x="10" y="20" fill="#555">load ${{F.toFixed(0)}} N</text>`;
}}
document.querySelectorAll('#explorer input,#explorer select').forEach(e=>e.addEventListener('input',upd)); upd();
function filt(c){{document.querySelectorAll('#evt tbody tr').forEach(r=>r.style.display=(!c||r.dataset.c===c)?'':'none')}}
function filtFull(){{document.querySelectorAll('#evt tbody tr').forEach(r=>r.style.display=r.dataset.f==='1'?'':'none')}}
function pf(s){{document.querySelectorAll('#pt tbody tr').forEach(r=>r.style.display=(!s||r.dataset.s===s)?'':'none')}}
</script></body></html>"""
out = ROOT / "docs" / "index.html"
out.write_text(page, encoding="utf-8")
print("wrote", out, len(page))
