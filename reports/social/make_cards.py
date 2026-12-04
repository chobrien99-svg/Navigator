import json, html
CSS = """
*{box-sizing:border-box;margin:0;padding:0}
body{width:1200px;height:675px;background:#0B0E13;color:#F5F8FC;font-family:'IBM Plex Sans',sans-serif;overflow:hidden;
 background-image:linear-gradient(rgba(255,255,255,.035) 1px,transparent 1px),linear-gradient(90deg,rgba(255,255,255,.035) 1px,transparent 1px);background-size:46px 46px}
.card{position:absolute;inset:0;padding:38px 48px 30px;display:grid;grid-template-rows:auto auto 1fr auto;gap:22px}
.top{display:flex;justify-content:space-between;align-items:flex-start;gap:24px}
.kicker{font-family:'IBM Plex Mono',monospace;font-size:13px;letter-spacing:.16em;text-transform:uppercase;color:#6EA0FF}
h1{font-family:'Space Grotesk',sans-serif;font-weight:700;font-size:52px;line-height:1;letter-spacing:-.02em;margin-top:10px}
.dek{font-family:'Space Grotesk',sans-serif;font-size:19px;color:#93A0B4;margin-top:10px;max-width:760px;line-height:1.3}
.badge{flex:none;border:2px solid #E98A82;color:#E98A82;padding:10px 14px;text-align:right;font-family:'IBM Plex Mono',monospace}
.badge b{display:block;font-family:'Space Grotesk',sans-serif;font-size:22px;color:#F5F8FC;letter-spacing:-.01em}
.badge span{font-size:12px;letter-spacing:.1em;text-transform:uppercase}
.stats{display:grid;grid-template-columns:repeat(4,1fr);gap:1px;background:rgba(255,255,255,.12);border:1px solid rgba(255,255,255,.12)}
.stat{background:#141922;padding:16px 18px;display:grid;gap:6px;align-content:start}
.stat b{font-family:'Space Grotesk',sans-serif;font-size:40px;line-height:1;font-variant-numeric:tabular-nums}
.stat span{font-size:14px;color:#AEB9C8;line-height:1.35}
.stat.pub b{color:#8FC9A8}.stat.red b{color:#E98A82}.stat.blue b{color:#6EA0FF}
.mid{display:grid;grid-template-columns:1.05fr 1fr;gap:32px;min-height:0}
h2{font-family:'IBM Plex Mono',monospace;font-size:12px;letter-spacing:.14em;text-transform:uppercase;color:#E3915F;margin-bottom:12px;font-weight:500}
ol.take{list-style:none;display:grid;gap:11px;counter-reset:t}
ol.take li{counter-increment:t;display:grid;grid-template-columns:28px 1fr;gap:10px;font-size:15.5px;line-height:1.38;color:#D6DCE5}
ol.take li::before{content:counter(t);font-family:'Space Grotesk',sans-serif;font-weight:700;color:#0B0E13;background:#E3915F;width:24px;height:24px;display:grid;place-items:center;font-size:14px;margin-top:1px}
ol.take b{color:#F5F8FC;font-weight:600}
.tl{position:relative;display:grid;gap:0;border-left:2px solid rgba(255,255,255,.16);margin-left:6px}
.tl div{display:grid;grid-template-columns:92px 1fr;gap:10px;padding:5px 0 5px 16px;position:relative;font-size:14px;color:#C7CFDA;line-height:1.3}
.tl div::before{content:"";position:absolute;left:-7px;top:9px;width:12px;height:12px;border-radius:50%;background:#0B0E13;border:2px solid #6EA0FF}
.tl div.bad::before{background:#E98A82;border-color:#E98A82}
.tl time{font-family:'IBM Plex Mono',monospace;font-size:12.5px;color:#93A0B4;padding-top:1px}
.tl div.bad span{color:#F5F8FC}
.foot{display:flex;justify-content:space-between;align-items:flex-end;gap:20px;border-top:1px solid rgba(255,255,255,.12);padding-top:12px;font-size:12px;color:#93A0B4}
.foot .brand{font-family:'Space Grotesk',sans-serif;font-size:16px;font-weight:600;color:#F5F8FC;white-space:nowrap}
.foot .brand i{font-style:normal;color:#6EA0FF}
"""
def card(d):
    stats="".join(f'<div class="stat {c}"><b>{v}</b><span>{t}</span></div>' for v,t,c in d["stats"])
    take="".join(f"<li><span>{t}</span></li>" for t in d["take"])
    tl="".join(f'<div class="{c}"><time>{a}</time><span>{b}</span></div>' for a,b,c in d["tl"])
    return f"""<!doctype html><html><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=IBM+Plex+Mono:wght@400;500&family=IBM+Plex+Sans:wght@400;500;600&family=Space+Grotesk:wght@500;600;700&display=swap" rel="stylesheet">
<style>{CSS}</style></head><body><div class="card">
<div class="top"><div><p class="kicker">{d['kicker']}</p><h1>{d['title']}</h1><p class="dek">{d['dek']}</p></div>
<div class="badge"><span>{d['badge_k']}</span><b>{d['badge']}</b><span>{d['badge_s']}</span></div></div>
<div class="stats">{stats}</div>
<div class="mid"><div><h2>Key takeaways</h2><ol class="take">{take}</ol></div><div><h2>How it unravelled</h2><div class="tl">{tl}</div></div></div>
<div class="foot"><span>{d['src']}</span><span class="brand">French Tech Journal · <i>France Navigator</i></span></div>
</div></body></html>"""

ET=dict(kicker="France Navigator · By the Record · Robotics",title="Enchanted Tools",
 dek="The Mirokaï robot maker, founded by Pepper and NAO co-creator Jérôme Monceaux, is in judicial liquidation.",
 badge_k="Paris court",badge="Liquidation",badge_s="1 Dec 2026",
 stats=[("≈€25M","equity raised by end 2023","blue"),("€4.8M","state aid declared on the EU register","pub"),("−€16.9M","net losses 2021–2024","red"),("€9.95M","financial debt at end 2024, up from €1.3M","red")],
 take=["<b>No announced round after the 2022 seed.</b> A €50M raise reported “in progress” in 2023 never closed.",
       "<b>2024 was the breaking point:</b> loss of €10.1M, cash down to €2.1M, debt up almost eightfold.",
       "<b>Public backing was heavy:</b> two France 2030 consortia, French Tech 2030 twice, a likely €3M research tax credit.",
       "<b>20 French patent applications</b> (7 granted) are among the assets for sale; bids are due 11 Dec."],
 tl=[("2021","Founded in Paris",""),("2022","€15M seed round",""),("2023","≈€10M more equity, unannounced",""),("2024","Loss €10.1M; debt €9.95M","bad"),("Jan 2026","2024 accounts filed 13 months late","bad"),("1 Nov 2026","Cessation of payments","bad"),("1 Dec 2026","Judicial liquidation opened","bad")],
 src="Sources: INPI RNE, BODACC, filed accounts, EU state-aid register, ANR, press. Full dossier on frenchtechjournal.com")
IV=dict(kicker="France Navigator · By the Record · Insect protein",title="Invers",
 dek="The Auvergne mealworm producer and its two sister companies are in court-supervised receivership.",
 badge_k="Clermont-Ferrand court",badge="Receivership",badge_s="16 Nov 2026",
 stats=[("≈€17M","private funding announced (2019 seed, 2022 Series A)","blue"),("€3.7M","public aid: i-Nov plus EU-register grants and advances","pub"),("×24","share capital in Jan 2026: €0.31M → €7.47M","blue"),("3","group companies in receivership the same day","red")],
 take=["<b>Not a liquidation:</b> the founder keeps running the company, with until 16 May 2027 to find a plan or a buyer.",
       "<b>Funded by the farm economy:</b> Crédit Agricole’s IDIA, Agri Impact, Limagrain, UI Investissement, Banque des Territoires.",
       "<b>Opaque books:</b> no annual accounts in the registry after 2020; €1.01M of public advances may now be owed.",
       "<b>Blames cheap Chinese imports;</b> four of France’s five biggest insect farmers have failed within a year."],
 tl=[("2018","Founded; €325k i-Nov grant",""),("2019","€1.8M seed round",""),("2022","€15M Series A",""),("2023","4,000 m² hatchery opens",""),("Jan 2026","Capital raised to €7.47M",""),("15 Sep 2026","Cessation of payments","bad"),("16 Nov 2026","Receivership for 3 companies","bad")],
 src="Sources: INPI RNE, BODACC, filed acts, EU state-aid register, MESR i-Nov data, press. Full dossier on frenchtechjournal.com")
import sys
out=sys.argv[1]
for name,d in [("enchanted_tools",ET),("invers",IV)]:
    open(f"{out}/{name}_infographic.html","w").write(card(d))
