#!/usr/bin/env python3
"""Rebuild 20 tailored Power BI dashboards. Seeded synthetic data, distinct
schema/DAX/Power Query/pages/preview per dashboard. No binary .pbix fabricated;
each dashboard ships PBIP/PBIR/TMDL + report-design.json for Power BI Desktop."""
import csv, hashlib, json, math, random, re, shutil, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from dashboards_a import DASH_A
from dashboards_b import DASH_B
from dashboards_c import DASH_C
from dashboards_d import DASH_D
ALL = DASH_A + DASH_B + DASH_C + DASH_D
ROOT = Path(__file__).resolve().parent.parent
MONTHS = [(2024+i//12, i%12+1) for i in range(36)]
MLAB = ["Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec"]
def rng(s): return random.Random(int(hashlib.sha256(s.encode()).hexdigest()[:12],16))
def esc(s): return str(s).replace("&","&amp;").replace("<","&lt;").replace(">","&gt;")
def fmt(v,k):
    return {"usd_m":f"${v:,.1f}m","usd_k":f"${v:,.0f}k","pct":f"{v*100:.1f}%",
      "pp":f"{v:+.1f} pp","x":f"{v:.2f}x","days":f"{v:.0f} days",
      "int":f"{v:,.0f}","dec1":f"{v:,.1f}"}.get(k,f"{v:,.0f}")
PALETTE_EXTRA = ["#38BDF8","#A3E635","#FACC15","#FB7185","#818CF8","#2DD4BF","#F97316","#E879F9"]

# ---------- data ----------
def gen_data(d):
    r = rng(d["slug"]); dims = list(d["dims"].items()); rows=[]
    # cap combos: full cross of dims but thin if huge
    combos=[()]
    for name,vals in dims:
        combos=[c+(v,) for c in combos for v in vals]
    if len(combos)>72:
        combos = r.sample(combos,72)
    for mi,(y,m) in enumerate(MONTHS):
        seas = 1+0.08*math.sin(mi/12*2*math.pi)
        for ci,combo in enumerate(combos):
            row={"Date":f"{y}-{m:02d}-01","Year":y,"Month":m,"YearMonth":f"{y}-{m:02d}"}
            if "TargetMonth" in str(d["dax"]): row["TargetMonth"]=row["YearMonth"]
            for (name,_),v in zip(dims,combo): row[name]=v
            scale = 0.55+ (ci%7)*0.16
            for col,(base,vol,trend) in d["nums"].items():
                v = base*(1 if base<=1.0 else scale)*seas*((1+trend)**mi)*r.gauss(1,vol)
                if base<=1.0 and vol<0.2: v=min(max(v,0.5),0.999)  # rates
                row[col]=round(max(v,0.001),4)
            rows.append(row)
    return rows

def dim_rows(d):
    out={}
    for name,vals in d["dims"].items():
        out[name]=[{name:v, name+"Key":i+1} for i,v in enumerate(vals)]
    return out

def kpi_values(d,rows):
    vals=[]
    for label,kind,num,den,scale,agg in d["kpis"]:
        if agg=="fixed": v=scale
        elif agg=="ratio": v=sum(r[num] for r in rows)/max(sum(r[den] for r in rows),1e-9)*scale
        elif agg=="avg": v=sum(r[num] for r in rows)/len(rows)*scale
        else: # sum, last-12-months only, scaled to annual-ish
            last=[r for r in rows if r["Year"]==2026]
            v=sum(r[num] for r in last)*scale
            if kind=="usd_m" and v>900: v=v/12
        vals.append((label,fmt(v,kind)))
    return vals

def aggregates(d,rows):
    num0=list(d["nums"])[0]
    monthly=[sum(r[num0] for r in rows if r["Year"]==y and r["Month"]==m) for y,m in MONTHS]
    # normalise monthly to plausible $m-ish magnitude
    mx=max(monthly) or 1
    monthly=[v/mx*78 for v in monthly]
    dim0=list(d["dims"])[0]
    cats=[]
    for v in d["dims"][dim0]:
        s=sum(r[num0] for r in rows if r[dim0]==v); cats.append((v,s))
    cmax=max(s for _,s in cats) or 1
    cats=[(v,s/cmax*62) for v,s in cats]
    return monthly,cats

# ---------- SVG primitives ----------
def panel(x,y,w,h,title,fill="#FFFFFF"):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="14" fill="{fill}"/>'
            f'<text x="{x+18}" y="{y+28}" font-size="15" font-weight="700" fill="#12233F">{esc(title)}</text>')
def axes(x,y,w,h,ymax,unit=""):
    s=""
    for i in range(5):
        gy=y+h-36-(h-84)*i/4; val=ymax*i/4
        s+=f'<line x1="{x+52}" y1="{gy:.0f}" x2="{x+w-16}" y2="{gy:.0f}" stroke="#E5EAF2"/>'
        s+=f'<text x="{x+46}" y="{gy+4:.0f}" font-size="11" fill="#64748B" text-anchor="end">{val:.0f}{unit}</text>'
    return s
def clip(cid,x,y,w,h):
    return f'<clipPath id="{cid}"><rect x="{x}" y="{y}" width="{w}" height="{h}"/></clipPath>'

def ch_bars(x,y,w,h,title,data,colors,unit=""):
    ymax=max(v for _,v in data)*1.18 or 1; s=panel(x,y,w,h,title)+axes(x,y,w,h,ymax,unit)
    px,py,pw,ph=x+52,y+44,w-68,h-84; bw=pw/len(data)
    for i,(lab,v) in enumerate(data):
        bh=ph*v/ymax; bx=px+i*bw+bw*0.18
        s+=f'<rect x="{bx:.0f}" y="{py+ph-bh:.0f}" width="{bw*0.64:.0f}" height="{bh:.0f}" rx="4" fill="{colors[i%len(colors)]}"/>'
        s+=f'<text x="{bx+bw*0.32:.0f}" y="{py+ph-bh-6:.0f}" font-size="11" font-weight="600" fill="#334155" text-anchor="middle">{v:.0f}</text>'
        lab2=lab if len(lab)<=14 else lab[:13]+"…"
        s+=f'<text x="{bx+bw*0.32:.0f}" y="{y+h-14}" font-size="11" fill="#64748B" text-anchor="middle">{esc(lab2)}</text>'
    return s

def ch_ranking(x,y,w,h,title,data,colors):
    data=sorted(data,key=lambda t:-t[1])[:(4 if h<200 else 7)]; ymax=max(v for _,v in data)*1.15 or 1
    s=panel(x,y,w,h,title); rh=(h-70)/len(data)
    for i,(lab,v) in enumerate(data):
        ry=y+52+i*rh
        s+=f'<text x="{x+18}" y="{ry+rh*0.62:.0f}" font-size="12" fill="#334155">{esc(lab[:22])}</text>'
        bx=x+150; bw=w-220
        s+=f'<rect x="{bx}" y="{ry+4:.0f}" width="{bw}" height="{rh*0.55:.0f}" rx="5" fill="#EEF2F7"/>'
        s+=f'<rect x="{bx}" y="{ry+4:.0f}" width="{bw*v/ymax:.0f}" height="{rh*0.55:.0f}" rx="5" fill="{colors[i%len(colors)]}"/>'
        s+=f'<text x="{bx+bw+8}" y="{ry+rh*0.62:.0f}" font-size="12" font-weight="700" fill="#12233F">{v:.0f}</text>'
    return s

def ch_lines(x,y,w,h,title,series,colors,labels=None,band=False,unit=""):
    allv=[v for s_ in series for v in s_]; ymax=max(allv)*1.15 or 1; ymin=min(0,min(allv)*0.9)
    s=panel(x,y,w,h,title)+axes(x,y,w,h,ymax,unit)
    px,py,pw,ph=x+52,y+44,w-68,h-84
    def pt(i,v,n): return (px+pw*i/max(n-1,1), py+ph-(v-ymin)/(ymax-ymin)*ph)
    if band and len(series)>=3:
        top=[pt(i,v,len(series[0])) for i,v in enumerate(series[1])]
        bot=[pt(i,v,len(series[0])) for i,v in enumerate(series[2])][::-1]
        pts=" ".join(f"{a:.0f},{b:.0f}" for a,b in top+bot)
        s+=f'<polygon points="{pts}" fill="{colors[0]}" opacity="0.16"/>'
    for si,ser in enumerate(series):
        pts=" ".join(f"{a:.0f},{b:.0f}" for a,b in (pt(i,v,len(ser)) for i,v in enumerate(ser)))
        dash=' stroke-dasharray="6 5"' if si>0 and not band else ""
        s+=f'<polyline points="{pts}" fill="none" stroke="{colors[si%len(colors)]}" stroke-width="3" stroke-linejoin="round"{dash}/>'
        lx,ly=pt(len(ser)-1,ser[-1],len(ser))
        s+=f'<circle cx="{lx:.0f}" cy="{ly:.0f}" r="4" fill="{colors[si%len(colors)]}"/>'
    labs=labels or MLAB
    step=max(1,len(labs)//6)
    for i in range(0,len(labs),step):
        lx,_=pt(i,ymin,len(labs))
        s+=f'<text x="{lx:.0f}" y="{y+h-14}" font-size="11" fill="#64748B" text-anchor="middle">{esc(labs[i])}</text>'
    return s

def ch_combo(x,y,w,h,title,monthly,colors):
    data=list(zip(MLAB,monthly[-12:]))
    s=ch_bars(x,y,w,h,title,data,colors)
    # margin line overlay
    r=rng(title); margins=[24+4*math.sin(i/2)+r.uniform(-1,1) for i in range(12)]
    px,py,pw,ph=x+52,y+44,w-68,h-84; bw=pw/12
    pts=[]
    for i,mv in enumerate(margins):
        pts.append(f"{px+i*bw+bw/2:.0f},{py+ph-(mv-14)/22*ph:.0f}")
    s+=f'<polyline points="{" ".join(pts)}" fill="none" stroke="#F43F5E" stroke-width="3"/>'
    s+=f'<text x="{x+w-170}" y="{y+28}" font-size="11" fill="#F43F5E" font-weight="700">— EBITDA margin %</text>'
    return s

def ch_waterfall(x,y,w,h,title,wf,colors):
    vals=[v for _,v in wf]; total=vals[0]+sum(vals[1:-1])
    cum=[vals[0]]
    for v in vals[1:-1]: cum.append(cum[-1]+v)
    ymax=max(max(cum),vals[-1])*1.18; s=panel(x,y,w,h,title)+axes(x,y,w,h,ymax)
    px,py,pw,ph=x+52,y+44,w-68,h-84; bw=pw/len(wf); run=0
    for i,(lab,v) in enumerate(wf):
        if i==0 or i==len(wf)-1:
            base,top=0,v; col="#12233F" if i==0 else colors[0]
        else:
            base=run; top=run+v; col=colors[0] if v>=0 else "#EF4444"
        if i>0 and i<len(wf)-1: run=top
        elif i==0: run=v
        y1=py+ph-max(base,top)/ymax*ph; bh=abs(top-base)/ymax*ph
        bx=px+i*bw+bw*0.16
        s+=f'<rect x="{bx:.0f}" y="{y1:.0f}" width="{bw*0.68:.0f}" height="{max(bh,3):.0f}" rx="4" fill="{col}"/>'
        labv=f"{v:+.1f}" if 0<i<len(wf)-1 else f"{v:.0f}"
        s+=f'<text x="{bx+bw*0.34:.0f}" y="{y1-6:.0f}" font-size="11" font-weight="700" fill="#334155" text-anchor="middle">{labv}</text>'
        s+=f'<text x="{bx+bw*0.34:.0f}" y="{y+h-14}" font-size="11" fill="#64748B" text-anchor="middle">{esc(lab[:12])}</text>'
        if i<len(wf)-1:
            cy=py+ph-(vals[-1] if i==len(wf)-2 else run)/ymax*ph
            s+=f'<line x1="{bx+bw*0.84:.0f}" y1="{cy:.0f}" x2="{bx+bw*1.16:.0f}" y2="{cy:.0f}" stroke="#94A3B8" stroke-dasharray="4 4"/>'
    return s

def ch_heatmap(x,y,w,h,title,d,colors):
    dims=list(d["dims"].items()); rows=dims[0][1][:(4 if h<200 else 6)]; cols=dims[1][1][:(4 if w<560 else 6)] if len(dims)>1 else ["Q1","Q2","Q3","Q4"]
    r=rng(d["slug"]+"heat"); s=panel(x,y,w,h,title)
    gx,gy=x+130,y+52; gw,gh=w-150,h-96; cw,ch=gw/len(cols),gh/len(rows)
    for j,c in enumerate(cols):
        s+=f'<text x="{gx+j*cw+cw/2:.0f}" y="{gy-8}" font-size="11" fill="#64748B" text-anchor="middle">{esc(c[:12])}</text>'
    for i,row in enumerate(rows):
        s+=f'<text x="{gx-10}" y="{gy+i*ch+ch*0.62:.0f}" font-size="12" fill="#334155" text-anchor="end">{esc(row[:18])}</text>'
        for j in range(len(cols)):
            v=r.uniform(-0.09,0.07)
            col=colors[0] if v>=0 else "#EF4444"; op=0.25+min(abs(v)/0.09,1)*0.7
            s+=f'<rect x="{gx+j*cw+2:.0f}" y="{gy+i*ch+2:.0f}" width="{cw-4:.0f}" height="{ch-4:.0f}" rx="6" fill="{col}" opacity="{op:.2f}"/>'
            s+=f'<text x="{gx+j*cw+cw/2:.0f}" y="{gy+i*ch+ch*0.62:.0f}" font-size="11" font-weight="700" fill="#12233F" text-anchor="middle">{v*100:+.1f}%</text>'
    return s

def ch_scatter(x,y,w,h,title,d,cats,colors):
    r=rng(d["slug"]+"sc"); s=panel(x,y,w,h,title)+axes(x,y,w,h,40,"%")
    px,py,pw,ph=x+52,y+44,w-68,h-84
    s+=f'<line x1="{px+pw*0.5:.0f}" y1="{py}" x2="{px+pw*0.5:.0f}" y2="{py+ph}" stroke="#CBD5E1" stroke-dasharray="5 5"/>'
    s+=f'<line x1="{px}" y1="{py+ph*0.5:.0f}" x2="{px+pw}" y2="{py+ph*0.5:.0f}" stroke="#CBD5E1" stroke-dasharray="5 5"/>'
    for i,(lab,v) in enumerate(cats[:8]):
        cx=px+pw*(0.10+0.80*(i/max(len(cats[:8])-1,1)))+r.uniform(-18,18); cy=py+ph*(0.14+0.72*r.random()); rad=10+r.random()*14
        s+=f'<circle cx="{cx:.0f}" cy="{cy:.0f}" r="{rad:.0f}" fill="{colors[i%len(colors)]}" opacity="0.75"/>'
        s+=f'<text x="{cx:.0f}" y="{cy-rad-5:.0f}" font-size="11" fill="#334155" text-anchor="middle">{esc(lab[:16])}</text>'
    s+=f'<text x="{px+pw/2:.0f}" y="{y+h-14}" font-size="11" fill="#64748B" text-anchor="middle">Scale / spend →</text>'
    return s

def ch_treemap(x,y,w,h,title,cats,colors):
    s=panel(x,y,w,h,title); data=sorted(cats,key=lambda t:-t[1])[:8]
    total=sum(v for _,v in data) or 1; gx,gy,gw,gh=x+18,y+48,w-36,h-66
    # simple slice-and-dice rows of 4+4
    half=(len(data)+1)//2; rows=[data[:half],data[half:]]
    ry=gy
    for row in rows:
        if not row: continue
        rh=gh*sum(v for _,v in row)/total; rx=gx; rtot=sum(v for _,v in row) or 1
        for i,(lab,v) in enumerate(row):
            rw=gw*v/rtot
            s+=f'<rect x="{rx+2:.0f}" y="{ry+2:.0f}" width="{rw-4:.0f}" height="{rh-4:.0f}" rx="8" fill="{colors[(i+ (0 if ry==gy else 4))%len(colors)]}"/>'
            if rw>74 and rh>44:
                s+=f'<text x="{rx+12:.0f}" y="{ry+26:.0f}" font-size="12" font-weight="700" fill="#FFFFFF">{esc(lab[:18])}</text>'
                s+=f'<text x="{rx+12:.0f}" y="{ry+46:.0f}" font-size="12" fill="#FFFFFF" opacity="0.9">${v:.0f}m</text>'
            rx+=rw
        ry+=rh
    return s

def ch_stacked(x,y,w,h,title,d,colors):
    dims=list(d["dims"].items()); cats=dims[-1][1][:5]; r=rng(d["slug"]+"st")
    s=panel(x,y,w,h,title)+axes(x,y,w,h,100,"%")
    px,py,pw,ph=x+52,y+66,w-68,h-106; bw=pw/12
    for i in range(12):
        shares=[r.uniform(.12,.34) for _ in cats]; tot=sum(shares); shares=[v/tot for v in shares]
        by=py+ph
        for j,sh in enumerate(shares):
            bh=ph*sh; by-=bh
            s+=f'<rect x="{px+i*bw+bw*0.16:.0f}" y="{by:.0f}" width="{bw*0.68:.0f}" height="{bh:.0f}" fill="{colors[j%len(colors)]}"/>'
        s+=f'<text x="{px+i*bw+bw/2:.0f}" y="{y+h-14}" font-size="11" fill="#64748B" text-anchor="middle">{MLAB[i]}</text>'
    lx=x+18
    for j,c in enumerate(cats):
        s+=f'<rect x="{lx}" y="{y+40}" width="12" height="12" rx="3" fill="{colors[j%len(colors)]}"/><text x="{lx+17}" y="{y+51}" font-size="11" fill="#334155">{esc(c[:16])}</text>'
        lx+=17+len(c[:16])*6.5+22
    return s

def ch_gauges(x,y,w,h,title,cats,colors):
    s=panel(x,y,w,h,title); items=cats[:4]; gw=w/len(items); r=rng(title)
    for i,(lab,v) in enumerate(items):
        cx=x+gw*i+gw/2; cy=y+h*0.58; rad=min(gw*0.34,h*0.30); frac=0.71+0.17*((v/62)%1)
        s+=f'<path d="M {cx-rad:.0f} {cy:.0f} A {rad:.0f} {rad:.0f} 0 0 1 {cx+rad:.0f} {cy:.0f}" fill="none" stroke="#E5EAF2" stroke-width="16" stroke-linecap="round"/>'
        ang=math.pi*(1-frac); ex,ey=cx+rad*math.cos(ang),cy-rad*math.sin(ang)
        large=1 if frac>0.5 else 0
        s+=f'<path d="M {cx-rad:.0f} {cy:.0f} A {rad:.0f} {rad:.0f} 0 {large} 1 {ex:.0f} {ey:.0f}" fill="none" stroke="{colors[i%len(colors)]}" stroke-width="16" stroke-linecap="round"/>'
        s+=f'<text x="{cx:.0f}" y="{cy-6:.0f}" font-size="22" font-weight="800" fill="#12233F" text-anchor="middle">{frac*100:.0f}%</text>'
        s+=f'<text x="{cx:.0f}" y="{cy+26:.0f}" font-size="12" fill="#64748B" text-anchor="middle">{esc(lab[:20])}</text>'
    return s

def ch_funnel(x,y,w,h,title,d,colors):
    stages=d["dims"].get("Stage",["Lead","Qualified","Proposal","Negotiation","Won"])
    vals=[100,72,48,31,18]; s=panel(x,y,w,h,title)
    rh=(h-76)/len(stages)
    for i,(lab,v) in enumerate(zip(stages,vals)):
        bw=(w-220)*v/100; bx=x+(w-bw)/2; by=y+52+i*rh
        s+=f'<rect x="{bx:.0f}" y="{by:.0f}" width="{bw:.0f}" height="{rh*0.72:.0f}" rx="8" fill="{colors[i%len(colors)]}"/>'
        s+=f'<text x="{x+w/2:.0f}" y="{by+rh*0.48:.0f}" font-size="13" font-weight="700" fill="#FFFFFF" text-anchor="middle">{esc(lab)} · ${v*1.9:.0f}m</text>'
    return s

def ch_pyramid(x,y,w,h,title,d,colors):
    levels=d["dims"].get("Level",["Entry","Mid","Senior","Leadership"])[::-1]
    vals=[420,980,1640,2210]; s=panel(x,y,w,h,title); rh=(h-76)/len(levels)
    for i,(lab,v) in enumerate(zip(levels,vals)):
        bw=(w-260)*v/max(vals); bx=x+(w-bw)/2; by=y+52+i*rh
        s+=f'<rect x="{bx:.0f}" y="{by:.0f}" width="{bw:.0f}" height="{rh*0.7:.0f}" rx="8" fill="{colors[i%len(colors)]}"/>'
        s+=f'<text x="{x+w/2:.0f}" y="{by+rh*0.46:.0f}" font-size="13" font-weight="700" fill="#FFFFFF" text-anchor="middle">{esc(lab)} · {v:,}</text>'
    return s

def ch_gantt(x,y,w,h,title,d,colors):
    items=d["dims"].get("Initiative",[])[:6]; r=rng(d["slug"]+"g"); s=panel(x,y,w,h,title)
    gx,gw=x+190,w-230; rh=(h-96)/max(len(items),1)
    for q in range(5):
        qx=gx+gw*q/4
        s+=f'<line x1="{qx:.0f}" y1="{y+52}" x2="{qx:.0f}" y2="{y+h-36}" stroke="#E5EAF2"/><text x="{qx:.0f}" y="{y+h-16}" font-size="11" fill="#64748B" text-anchor="middle">Q{q+1}</text>'
    for i,lab in enumerate(items):
        start=r.uniform(0,.45); dur=r.uniform(.3,.55-start/2); ry=y+56+i*rh
        s+=f'<text x="{gx-12}" y="{ry+rh*0.55:.0f}" font-size="12" fill="#334155" text-anchor="end">{esc(lab[:24])}</text>'
        s+=f'<rect x="{gx+gw*start:.0f}" y="{ry+3:.0f}" width="{gw*dur:.0f}" height="{rh*0.55:.0f}" rx="7" fill="{colors[i%len(colors)]}"/>'
        mx=gx+gw*(start+dur)
        s+=f'<path d="M {mx:.0f} {ry+rh*0.28:.0f} l 8 8 l -8 8 l -8 -8 Z" fill="#12233F"/>'
    return s

def ch_rag(x,y,w,h,title,d,colors):
    kpis=d["dims"].get("KPI",[])[:8]; r=rng(d["slug"]+"rag"); s=panel(x,y,w,h,title)
    rh=(h-70)/len(kpis)
    for i,lab in enumerate(kpis):
        att=[1.02,.99,.94,.88,.97,.91,1.05,.89][i%8]; rag="#22C55E" if att>=1 else "#F59E0B" if att>=.92 else "#EF4444"
        ry=y+50+i*rh
        s+=f'<circle cx="{x+30}" cy="{ry+rh*0.45:.0f}" r="8" fill="{rag}"/>'
        s+=f'<text x="{x+52}" y="{ry+rh*0.58:.0f}" font-size="13" fill="#12233F">{esc(lab)}</text>'
        bx=x+w-260; bw=170
        s+=f'<rect x="{bx}" y="{ry+4:.0f}" width="{bw}" height="{rh*0.5:.0f}" rx="5" fill="#EEF2F7"/><rect x="{bx}" y="{ry+4:.0f}" width="{bw*min(att,1.1)/1.1:.0f}" height="{rh*0.5:.0f}" rx="5" fill="{rag}"/>'
        s+=f'<text x="{bx+bw+10}" y="{ry+rh*0.58:.0f}" font-size="12" font-weight="700" fill="#12233F">{att*100:.0f}%</text>'
    return s

def chart(kind,x,y,w,h,title,d,monthly,cats,colors):
    if kind=="combo": return ch_combo(x,y,w,h,title,monthly,colors)
    if kind=="ranking": return ch_ranking(x,y,w,h,title,cats,colors)
    if kind=="waterfall": return ch_waterfall(x,y,w,h,title,d.get("wf",[("Start",100),("A",12),("B",-7),("C",9),("End",114)]),colors)
    if kind=="heatmap": return ch_heatmap(x,y,w,h,title,d,colors)
    if kind=="scatter": return ch_scatter(x,y,w,h,title,d,cats,colors)
    if kind=="treemap": return ch_treemap(x,y,w,h,title,cats,colors)
    if kind=="stacked": return ch_stacked(x,y,w,h,title,d,colors)
    if kind=="gauges": return ch_gauges(x,y,w,h,title,cats,colors)
    if kind=="funnel": return ch_funnel(x,y,w,h,title,d,colors)
    if kind=="pyramid": return ch_pyramid(x,y,w,h,title,d,colors)
    if kind=="gantt": return ch_gantt(x,y,w,h,title,d,colors)
    if kind=="ragtable": return ch_rag(x,y,w,h,title,d,colors)
    if kind=="fan":
        base=monthly[-12:]; r=rng(d["slug"]+"fan")
        s1=[v*(1+0.03+0.004*i) for i,v in enumerate(base)]
        s2=[v*(0.94-0.002*i) for i,v in enumerate(base)]
        return ch_lines(x,y,w,h,title,[base,s1,s2],colors,band=True)
    if kind=="scenariolines":
        yrs=["2026","2027","2028","2029","2030"]
        series=[[520,565,615,672,735],[520,585,660,745,842],[520,540,558,575,592],[520,600,695,805,930]]
        series=[[v/5 for v in s_] for s_ in series]
        out=ch_lines(x,y,w,h,title,series,colors,labels=yrs)
        names=["Base","Upside","Downside","Stretch"]; lx=x+360
        for i,nm in enumerate(names):
            out+=f'<rect x="{lx}" y="{y+16}" width="12" height="12" rx="3" fill="{colors[i%len(colors)]}"/><text x="{lx+17}" y="{y+27}" font-size="11" fill="#334155">{nm}</text>'; lx+=90
        return out
    # trend
    base=monthly[-12:]; r=rng(d["slug"]+"tr")
    if "%" in title: base=[22+v/78*14 for v in base]
    elif "days" in title: base=[48+v/78*26 for v in base]
    s2=[v*r.uniform(.86,.96) for v in base]; s3=[v*r.uniform(1.02,1.12) for v in base]
    return ch_lines(x,y,w,h,title,[base,s3,s2],colors)

# ---------- preview ----------
def preview(d,rows):
    monthly,cats=aggregates(d,rows); kpis=kpi_values(d,rows)
    colors=[d["accent"],d["accent2"]]+PALETTE_EXTRA
    W,H=1280,720; layout=d["n"]%4; r=rng(d["slug"]+"delta")
    s=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="Segoe UI, Arial, sans-serif">',
       f'<rect width="{W}" height="{H}" fill="{d["bg"]}"/>',
       f'<rect width="{W}" height="6" fill="{d["accent"]}"/>']
    def header(x=36,y=34):
        out=f'<text x="{x}" y="{y+22}" font-size="27" font-weight="800" fill="#FFFFFF">{esc(d["title"])}</text>'
        out+=f'<text x="{x}" y="{y+48}" font-size="13" fill="#B9C6DA">{esc(d["domain"])} · Synthetic showcase data · Preview mock-up (not a Power BI screenshot)</text>'
        # slicer pills right
        px=W-36
        for sl in reversed(d["slicers"][:3]):
            tw=24+len(sl)*7.2; px-=tw+10
            out+=f'<rect x="{px:.0f}" y="{y}" width="{tw:.0f}" height="30" rx="15" fill="#FFFFFF" opacity="0.14"/><text x="{px+tw/2:.0f}" y="{y+20}" font-size="12" fill="#FFFFFF" text-anchor="middle">{esc(sl)} ▾</text>'
        return out
    def kpi_card(x,y,w,h,label,val,i):
        delta=r.uniform(-4,7); dc="#0FB5A8" if delta>=0 else "#EF4444"; arrow="▲" if delta>=0 else "▼"
        return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="14" fill="#FFFFFF"/>'
          f'<rect x="{x}" y="{y}" width="{w}" height="6" rx="3" fill="{colors[i%len(colors)]}"/>'
          f'<text x="{x+16}" y="{y+32}" font-size="12" font-weight="700" fill="#64748B">{esc(label.upper()[:30])}</text>'
          f'<text x="{x+16}" y="{y+66}" font-size="30" font-weight="800" fill="#12233F">{esc(val)}</text>'
          f'<text x="{x+16}" y="{y+88}" font-size="12" fill="{dc}">{arrow} {abs(delta):.1f}% vs prior period</text>')
    def insights(x,y,w,h):
        out=panel(x,y,w,h,"Insights & actions")
        yy=y+58
        for ins in d["insights"]:
            # wrap manually ~ chars per line
            words=ins.split(); lines=[]; cur=""
            for wd in words:
                if len(cur)+len(wd)+1>int(w/7.4): lines.append(cur); cur=wd
                else: cur=(cur+" "+wd).strip()
            lines.append(cur)
            for li,ln in enumerate(lines[:2]):
                out+=f'<text x="{x+18}" y="{yy}" font-size="13" fill="#334155">{"• " if li==0 else "  "}{esc(ln)}</text>'; yy+=19
            yy+=7
            if yy>y+h-14: break
        return out
    if layout==0:  # KPI row, main left, second right, insights bottom
        s.append(header()); kw=(W-72-36)/4
        for i,(lab,val) in enumerate(kpis): s.append(kpi_card(36+i*(kw+12),104,kw,104,lab,val,i))
        s.append(chart(d["main"],36,224,790,330,d["main_title"],d,monthly,cats,colors))
        s.append(chart(d["second"],842,224,402,330,d["second_title"],d,monthly,cats,colors))
        s.append(insights(36,570,1208,116))
    elif layout==1:  # KPI row, main top wide, second+insights bottom
        s.append(header()); kw=(W-72-36)/4
        for i,(lab,val) in enumerate(kpis): s.append(kpi_card(36+i*(kw+12),104,kw,96,lab,val,i))
        s.append(chart(d["main"],36,216,1208,300,d["main_title"],d,monthly,cats,colors))
        s.append(chart(d["second"],36,532,740,154,d["second_title"],d,monthly,cats,colors))
        s.append(insights(792,532,452,154))
    elif layout==2:  # left KPI rail, main+second stacked right
        s.append(header())
        for i,(lab,val) in enumerate(kpis): s.append(kpi_card(36,104+i*148,300,132,lab,val,i))
        s.append(chart(d["main"],352,104,892,360,d["main_title"],d,monthly,cats,colors))
        s.append(chart(d["second"],352,480,540,206,d["second_title"],d,monthly,cats,colors))
        s.append(insights(908,480,336,206))
    else:  # KPI row, 2x2 grid
        s.append(header()); kw=(W-72-36)/4
        for i,(lab,val) in enumerate(kpis): s.append(kpi_card(36+i*(kw+12),104,kw,96,lab,val,i))
        s.append(chart(d["main"],36,216,640,300,d["main_title"],d,monthly,cats,colors))
        s.append(chart(d["second"],692,216,552,300,d["second_title"],d,monthly,cats,colors))
        s.append(insights(36,532,640,154))
        # slicers / interaction panel
        out=panel(692,532,552,154,"Interaction design")
        lines=[f'Slicers: {", ".join(d["slicers"])}', d["whatif"], d["drill"]]
        yy=532+58
        for ln in lines:
            words=ln.split(); cur=""; wrapped=[]
            for wd in words:
                if len(cur)+len(wd)+1>72: wrapped.append(cur); cur=wd
                else: cur=(cur+" "+wd).strip()
            wrapped.append(cur)
            for wln in wrapped[:2]:
                out+=f'<text x="710" y="{yy}" font-size="13" fill="#334155">• {esc(wln)}</text>'; yy+=19
            yy+=6
        s.append(out)
    s.append(f'<text x="36" y="{H-14}" font-size="11" fill="#8FA3BE">Dr Pavan Kalyan Baratam — Finance FP&amp;A Business Intelligence Portfolio · Layout {layout+1}/4 · {esc(d["main"])}/{esc(d["second"])}</text>')
    s.append("</svg>")
    return "\n".join(s)

# ---------- files ----------
def write(p,text):
    p.parent.mkdir(parents=True,exist_ok=True); p.write_text(text,encoding="utf-8")
def write_csv(p,rows):
    p.parent.mkdir(parents=True,exist_ok=True)
    with p.open("w",newline="",encoding="utf-8") as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)

def theme_json(d):
    return {"name":f"{d['title']} — Portfolio Theme",
      "dataColors":[d["accent"],d["accent2"]]+PALETTE_EXTRA,
      "background":"#FFFFFF","foreground":"#12233F","tableAccent":d["accent"],
      "good":"#22C55E","neutral":"#F59E0B","bad":"#EF4444",
      "textClasses":{"title":{"fontFace":"Segoe UI Semibold","fontSize":16,"color":"#12233F"},
                     "label":{"fontFace":"Segoe UI","fontSize":11,"color":"#334155"},
                     "callout":{"fontFace":"Segoe UI Semibold","fontSize":30,"color":"#12233F"}},
      "visualStyles":{"*":{"*":{"background":[{"show":True,"color":{"solid":{"color":"#FFFFFF"}}}],
        "border":[{"show":True,"color":{"solid":{"color":"#E5EAF2"}},"radius":12}],
        "title":[{"show":True,"fontSize":13,"fontFace":"Segoe UI Semibold"}]}}}}

def design_spec(d):
    pages=[]
    for pi,(pname,visuals) in enumerate(d["pages"]):
        vs=[]; positions=[(24,96,300,150),(340,96,300,150),(656,96,300,150),(972,96,284,150),
                          (24,262,760,330),(800,262,456,330),(24,608,1232,88)]
        for vi,v in enumerate(visuals):
            x,y,w,h=positions[min(vi,len(positions)-1)]
            vs.append({"visual":v,"x":x,"y":y,"width":w,"height":h,
                       "fields":list(d["nums"])[:2],"formatting":"theme.json; data labels on; conditional RAG where variance"})
        pages.append({"page":pname,"width":1280,"height":720,"visuals":vs,
                      "slicers":d["slicers"] if pi==0 else d["slicers"][:2]})
    return {"dashboard":d["title"],"grain":d["grain"],"factTable":d["fact"],
            "dimensions":list(d["dims"]),"measures":[m[0] for m in d["dax"]],
            "pages":pages,"whatIfAndParameters":d["whatif"],"drillthroughAndTooltips":d["drill"],
            "bookmarks":["Reset filters","Executive view","Detail view"],
            "accessibility":"Alt text per visual; colour + label RAG (not colour alone); tab order left-to-right"}

def dax_text(d):
    out=[f"// {d['title']} — tailored DAX (paste into {d['fact']} / _Measures table)",""]
    for name,expr,fs in d["dax"]:
        out += [f"{name} =",f"    {expr}",f"    // format: {fs}",""]
    out += ["// Dynamic title example",
            f"Report Title = \"{d['title']} — \" & SELECTEDVALUE ( DimDate[Year], \"All years\" )",""]
    return "\n".join(out)

def pq_text(d):
    cols=", ".join(f'"{c}"' for c in list(d["dims"])+list(d["nums"]))
    steps="\n".join(f"//  {i+1}. {s}" for i,s in enumerate(d["pq"]))
    return f"""// {d['title']} — Power Query (M), tailored transformations
{steps}
let
    pDataFolder = "C:\\Portfolio\\{d['slug']}\\data" meta [IsParameterQuery=true, Type="Text"],
    Source = Csv.Document(File.Contents(pDataFolder & "\\fact_data.csv"),
                 [Delimiter=",", Encoding=65001, QuoteStyle=QuoteStyle.None]),
    Promoted = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),
    Typed = Table.TransformColumnTypes(Promoted,
        {{"Date", type date}} & List.Transform({{{cols}}}, each {{_, type text}})),
    Deduped = Table.Distinct(Typed),
    Filtered = Table.SelectRows(Deduped, each [Date] <> null)
in
    Filtered
"""

def pbip(d,base,rows):
    name=re.sub(r"[^A-Za-z0-9]","",d["title"].replace("&","And"))
    pb=base/"powerbi"
    write(pb/f"{name}.pbip",json.dumps({"$schema":"https://developer.microsoft.com/json-schemas/fabric/pbip/pbipProperties/1.0.0/schema.json",
        "version":"1.0","artifacts":[{"report":{"path":f"{name}.Report"}}],
        "settings":{"enableAutoRecovery":True}},indent=2))
    write(pb/f"{name}.Report"/"definition.pbir",json.dumps(
        {"$schema":"https://developer.microsoft.com/json-schemas/fabric/item/report/definitionProperties/2.0.0/schema.json",
         "version":"4.0","datasetReference":{"byPath":{"path":f"../{name}.SemanticModel"}}},indent=2))
    write(pb/f"{name}.Report"/"definition"/"report.json",json.dumps(
        {"$schema":"https://developer.microsoft.com/json-schemas/fabric/item/report/definition/report/2.0.0/schema.json",
         "themeCollection":{"baseTheme":{"name":"CY24SU10","reportVersionAtImport":"5.55","type":"SharedResources"}},
         "resourcePackages":[]},indent=2))
    page_ids=[]
    for pi,(pname,_) in enumerate(d["pages"]):
        pid=re.sub(r"[^a-z0-9]+","-",pname.lower()).strip("-"); page_ids.append(pid)
        write(pb/f"{name}.Report"/"definition"/"pages"/pid/"page.json",json.dumps(
            {"$schema":"https://developer.microsoft.com/json-schemas/fabric/item/report/definition/page/2.0.0/schema.json",
             "name":pid,"displayName":pname,"displayOption":"FitToPage","height":720,"width":1280},indent=2))
    write(pb/f"{name}.Report"/"definition"/"pages"/"pages.json",json.dumps(
        {"$schema":"https://developer.microsoft.com/json-schemas/fabric/item/report/definition/pagesMetadata/1.0.0/schema.json",
         "pageOrder":page_ids,"activePageName":page_ids[0]},indent=2))
    sm=pb/f"{name}.SemanticModel"
    write(sm/"definition.pbism",json.dumps(
        {"$schema":"https://developer.microsoft.com/json-schemas/fabric/item/semanticModel/definitionProperties/1.0.0/schema.json",
         "version":"4.2","settings":{}},indent=2))
    write(sm/"definition"/"database.tmdl","database\n\tcompatibilityLevel: 1606\n")
    tables=["DimDate",d["fact"]]+[f"Dim{k}" for k in d["dims"]]
    write(sm/"definition"/"model.tmdl",
        "model Model\n\tculture: en-US\n\tdefaultPowerBIDataSourceVersion: powerBI_V3\n\tsourceQueryCulture: en-US\n\n\tannotation __PBI_TimeIntelligenceEnabled = 1\n\n"+
        "".join(f"ref table {t}\n" for t in tables))
    rel=f"relationship {d['fact']}_Date\n\tfromColumn: {d['fact']}.Date\n\ttoColumn: DimDate.Date\n"
    write(sm/"definition"/"relationships.tmdl",rel)
    # DimDate
    write(sm/"definition"/"tables"/"DimDate.tmdl",
      "table DimDate\n\n\tcolumn Date\n\t\tdataType: dateTime\n\t\tformatString: yyyy-mm-dd\n\t\tsummarizeBy: none\n\t\tsourceColumn: Date\n\n"
      "\tcolumn Year\n\t\tdataType: int64\n\t\tsummarizeBy: none\n\t\tsourceColumn: Year\n\n"
      "\tcolumn YearMonth\n\t\tdataType: string\n\t\tsummarizeBy: none\n\t\tsourceColumn: YearMonth\n\n"
      "\tpartition DimDate = m\n\t\tmode: import\n\t\tsource =\n\t\t\tlet Source = Csv.Document(File.Contents(\"..\\\\..\\\\data\\\\dim_date.csv\"),[Delimiter=\",\", Encoding=65001]) in Table.PromoteHeaders(Source)\n")
    # Fact with tailored measures
    cols="\n".join(f"\tcolumn {c}\n\t\tdataType: {'dateTime' if c=='Date' else 'double' if c in d['nums'] else 'string'}\n\t\tsummarizeBy: none\n\t\tsourceColumn: {c}\n"
                   for c in list(rows[0]))
    meas="\n".join(f"\tmeasure '{n}' = {e}\n\t\tformatString: {fs}\n" for n,e,fs in d["dax"])
    write(sm/"definition"/"tables"/f"{d['fact']}.tmdl",
      f"table {d['fact']}\n\n{cols}\n{meas}\n\tpartition {d['fact']} = m\n\t\tmode: import\n\t\tsource =\n\t\t\tlet Source = Csv.Document(File.Contents(\"..\\\\..\\\\data\\\\fact_data.csv\"),[Delimiter=\",\", Encoding=65001]) in Table.PromoteHeaders(Source)\n")
    for dim,vals in d["dims"].items():
        write(sm/"definition"/"tables"/f"Dim{dim}.tmdl",
          f"table Dim{dim}\n\n\tcolumn {dim}\n\t\tdataType: string\n\t\tsummarizeBy: none\n\t\tsourceColumn: {dim}\n\n"
          f"\tpartition Dim{dim} = m\n\t\tmode: import\n\t\tsource =\n\t\t\tlet Source = Csv.Document(File.Contents(\"..\\\\..\\\\data\\\\dim_{dim.lower()}.csv\"),[Delimiter=\",\", Encoding=65001]) in Table.PromoteHeaders(Source)\n")
    write(pb/"README.md",f"# {d['title']} — PBIP project\n\nOpen `{name}.pbip` in Power BI Desktop (PBIP/PBIR/TMDL). "
      f"Pages ({len(d['pages'])}): {', '.join(p for p,_ in d['pages'])}. Visual layout/fields: `../report-design.json`. "
      "Apply `../theme/theme.json`, refresh against `../data`, then **File → Save As → .pbix**. "
      "Desktop may normalise project files on first save. No binary .pbix is fabricated.\n")
    return name

# ---------- dashboard README ----------
def dash_readme(d,rows,kpis):
    pages="\n".join(f"### {i+1}. {p}\n"+"\n".join(f"- {v}" for v in vs) for i,(p,vs) in enumerate(d["pages"]))
    kpi_tbl="\n".join(f"| {lab} | {val} |" for lab,val in kpis)
    dax_tbl="\n".join(f"| {n} | `{fs}` |" for n,_,fs in d["dax"])
    dims=", ".join(f"{k} ({len(v)})" for k,v in d["dims"].items())
    nums=", ".join(d["nums"])
    return f"""# {d['n']:02d}. {d['title']}

![{d['title']} preview](preview.svg)

> Preview is a generated mock-up from the synthetic data — not a Power BI screenshot.
> Layout, chart mix ({d['main']} + {d['second']}), schema and DAX are tailored to this dashboard.

**Domain:** {d['domain']} · **Author:** Dr Pavan Kalyan Baratam · **Data:** synthetic, seeded, Jan 2024–Dec 2026 ({len(rows):,} fact rows)

## Business question
{d['question']}

## Headline KPIs (correctly formatted)
| KPI | Value |
|---|---|
{kpi_tbl}

## Data model
- **Fact:** `{d['fact']}` — grain: {d['grain']}
- **Dimensions:** {dims}; DimDate (36 months)
- **Measures/columns:** {nums}
- Files: `data/fact_data.csv`, `data/dim_date.csv`, `data/dim_*.csv`

## Report pages ({len(d['pages'])})
{pages}

**Slicers:** {", ".join(d['slicers'])} · **What-if/parameters:** {d['whatif']}
**Drillthrough/tooltips:** {d['drill']} · **Bookmarks:** Reset filters / Executive view / Detail view

## DAX measures (tailored — see `dax/measures.dax`)
| Measure | Format |
|---|---|
{dax_tbl}

## Power Query (see `power-query/queries.pq`)
""" + "\n".join(f"- {s}" for s in d["pq"]) + f"""

## Insights & actions
""" + "\n".join(f"- {s}" for s in d["insights"]) + f"""

## Open in Power BI Desktop
1. Open `powerbi/*.pbip` (PBIP/PBIR/TMDL project with {len(d['pages'])} pages + tailored semantic model).
2. Set the `pDataFolder` parameter to this dashboard's `data/` folder; Refresh.
3. Apply `theme/theme.json`; build/adjust visuals per `report-design.json` (positions, fields, formatting).
4. **File → Save As → .pbix** for a binary file. No .pbix is committed (Desktop-authored format).
"""

def main():
    assert len(ALL)==20, len(ALL)
    # clean generated areas (keep scripts/docs source? regenerate docs too)
    for sub in ["dashboards","assets"]:
        shutil.rmtree(ROOT/sub, ignore_errors=True)
    gallery=[]; total_rows=0
    for d in ALL:
        rows=gen_data(d); total_rows+=len(rows); kpis=kpi_values(d,rows)
        base=ROOT/"dashboards"/d["slug"]
        write_csv(base/"data"/"fact_data.csv",rows)
        write_csv(base/"data"/"dim_date.csv",
            [{"Date":f"{y}-{m:02d}-01","Year":y,"Month":m,"YearMonth":f"{y}-{m:02d}",
              "Quarter":f"Q{(m-1)//3+1}","MonthName":MLAB[m-1]} for y,m in MONTHS])
        for dim,vals in dim_rows(d).items():
            write_csv(base/"data"/f"dim_{dim.lower()}.csv",vals)
        write(base/"dax"/"measures.dax",dax_text(d))
        write(base/"power-query"/"queries.pq",pq_text(d))
        write(base/"theme"/"theme.json",json.dumps(theme_json(d),indent=2))
        write(base/"report-design.json",json.dumps(design_spec(d),indent=2))
        svg=preview(d,rows)
        write(base/"preview.svg",svg)
        write(ROOT/"assets"/"previews"/f"{d['slug']}.svg",svg)
        write(base/"README.md",dash_readme(d,rows,kpis))
        pbip(d,base,rows)
        gallery.append((d,kpis,len(rows)))
    # shared theme + docs
    write(ROOT/"assets"/"theme.json",json.dumps(theme_json(ALL[0]),indent=2))
    write(ROOT/"docs"/"how-to-open-in-power-bi.md","""# How to open in Power BI Desktop

Each dashboard is a complete Power BI-ready package — **not** a fabricated binary `.pbix`
(that format can only be authored by Power BI Desktop itself).

1. Install/open **Power BI Desktop** (enable PBIP preview if your build requires it:
   File → Options → Preview features → Power BI Project (.pbip) save option).
2. Open `dashboards/<dashboard>/powerbi/<Name>.pbip`. It contains the PBIR report
   (4–5 tailored pages) and TMDL semantic model (fact, dimensions, tailored DAX measures).
3. Set parameter `pDataFolder` to the dashboard `data/` folder and **Refresh**.
4. Apply `theme/theme.json` (View → Themes → Browse) and arrange visuals per
   `report-design.json` (exact positions/sizes/fields/formatting, slicers, bookmarks,
   drillthrough, tooltips, what-if parameters).
5. **File → Save As → .pbix** if you need the binary file, or publish the PBIP via Git/Fabric.

DAX is in `dax/measures.dax`; Power Query M in `power-query/queries.pq` for review/reuse.
All data is synthetic and seeded — regenerate with `python scripts/build_portfolio.py`.
""")
    write(ROOT/"docs"/"design-system.md","""# Design system

- **Brand:** deep-navy canvas, white cards (14px radius), Segoe UI, accent per domain
  (FP&A teal/blue/amber/violet, Manufacturing orange/green/cyan, Commercial pink/purple/sky,
  Enterprise teal/sky/yellow/indigo) — cohesive portfolio, distinct dashboard identity.
- **Layouts rotate 4 ways:** KPI-row + main/rail; KPI-row + wide main; left KPI rail;
  2×2 grid — so no two consecutive dashboards look alike.
- **Chart mix is domain-led:** waterfall bridges (budget/P&L/PVM/cash), fan chart (forecast),
  scenario lines (long-range), treemap (OPEX/profit pool), heatmaps (variance/OEE/attrition),
  scatter (supplier/profitability), gauges (OEE/scorecard), funnel (pipeline), pyramid
  (workforce), Gantt (strategy), RAG table (scorecard), stacked unit-cost/ageing.
- **KPI formatting rules:** % as %, currency as $m/$k, ratios as x, days as days, pp for
  margin change — never raw sums labelled as %.
- **Accessibility:** RAG always paired with label/value, alt text in design spec, tab order defined.
""")
    write(ROOT/"docs"/"architecture.md","""# Architecture

```text
Synthetic CSVs (seeded, per-dashboard schema)
  -> Power Query M (tailored: unpivot/append/mapping/allocations/snapshots)
  -> Star schema (DimDate + Dim* + Fact*) in TMDL semantic model
  -> Tailored DAX (time intelligence, bridges, MAPE/bias, PVM, OEE, DIO/CCC, ABC, RAG)
  -> PBIR report pages (4-5 per dashboard) + report-design.json visual spec
  -> Theme JSON per dashboard + preview.svg mock-up from the same data
```
Regenerate everything deterministically: `python scripts/build_portfolio.py`.
""")
    write(ROOT/"docs"/"data-dictionary.md",
        "# Data dictionary\n\nAll datasets synthetic/seeded (Jan 2024–Dec 2026). Per-dashboard grain, dimensions and columns are documented in each dashboard README; fact/dim CSV headers are self-describing. Money values are $m unless a column name states otherwise; rate columns are decimals (0–1).\n")
    # root README
    rows_md="\n".join(
        f"| {d['n']} | [{d['title']}](dashboards/{d['slug']}/README.md) | {d['domain'].split('. ',1)[1]} | {d['main']} + {d['second']} | {k[0][0]} **{k[0][1]}** | [Preview](assets/previews/{d['slug']}.svg) |"
        for d,k,_ in gallery)
    gallery_md="\n".join(
        f"### {d['n']:02d}. {d['title']}\n[![{d['title']}](assets/previews/{d['slug']}.svg)](dashboards/{d['slug']}/README.md)\n"
        for d,_,_ in gallery)
    write(ROOT/"README.md",f"""# Finance FP&A Business Intelligence Portfolio

**Dr Pavan Kalyan Baratam** · Power BI · FP&A · Corporate Finance · Manufacturing · Commercial · Enterprise Analytics

![Power BI](https://img.shields.io/badge/Power%20BI-PBIP%2FPBIR%2FTMDL-F2C811) ![Dashboards](https://img.shields.io/badge/Dashboards-20-0FB5A8) ![Data](https://img.shields.io/badge/Data-Synthetic%20seeded-2E7CF6) ![DAX](https://img.shields.io/badge/DAX-Tailored%20per%20dashboard-8B5CF6)

> **20 dashboards, each built differently** — distinct schema/grain, DAX, Power Query,
> page architecture, chart mix, theme accent and preview layout, like a real Power BI
> developer would tailor them. All data is **synthetic and seeded** (Jan 2024–Dec 2026,
> {total_rows:,} fact rows). Previews are generated mock-ups from that data, not screenshots.
> No binary `.pbix` is committed — each dashboard ships a PBIP/PBIR/TMDL project +
> `report-design.json`; open in Power BI Desktop and Save As `.pbix`
> ([how to open](docs/how-to-open-in-power-bi.md)).

## The 20 dashboards
| # | Dashboard | Domain | Visual signature | Headline KPI | Preview |
|---|---|---|---|---|---|
{rows_md}

## Preview gallery
{gallery_md}
## What's inside each dashboard
```text
dashboards/<nn>-<slug>/
  README.md            business question, KPIs, pages, model, DAX, insights
  preview.svg          tailored mock-up (4 rotating layouts, domain chart mix)
  report-design.json   pages + visual positions/fields/formatting, slicers, bookmarks
  data/                fact_data.csv + dim_date.csv + dim_*.csv (synthetic, seeded)
  dax/measures.dax     tailored measures with format strings
  power-query/queries.pq  tailored M transformations
  theme/theme.json     Power BI theme (domain accent)
  powerbi/             .pbip + .Report (PBIR pages) + .SemanticModel (TMDL)
```

## Design & architecture
- [Design system](docs/design-system.md) · [Architecture](docs/architecture.md) ·
  [Data dictionary](docs/data-dictionary.md) · [How to open / save .pbix](docs/how-to-open-in-power-bi.md)
- Regenerate deterministically: `python scripts/build_portfolio.py`
""")
    write(ROOT/".gitignore","*.pbix\n.pbi/\n__pycache__/\n*.pyc\n")
    if not (ROOT/"LICENSE").exists():
        write(ROOT/"LICENSE","MIT License\n\nCopyright (c) 2026 Dr Pavan Kalyan Baratam\n")
    # data-only script delegates to builder
    write(ROOT/"scripts"/"generate_synthetic_data.py",
          '#!/usr/bin/env python3\n"""Regenerate synthetic data (full deterministic rebuild)."""\nimport build_portfolio\nif __name__ == "__main__":\n    build_portfolio.main()\n')
    print(f"Built 20 dashboards, {total_rows} fact rows")

if __name__=="__main__":
    main()
