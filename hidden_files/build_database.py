#!/usr/bin/env python3
import json, csv, re, collections, pathlib
BASE = pathlib.Path.home()/"workspace/goals/u-s-political-media-ownership-map-top-25-creators"
FRAG = BASE/"hidden_files/db-fragments"; OUT = BASE/"files/database"; OUT.mkdir(parents=True, exist_ok=True)
load = lambda n: json.load(open(FRAG/n))
f2a,f2b,f2c,f2d,aud = load("fragment-2a.json"),load("fragment-2b.json"),load("fragment-2c.json"),load("fragment-2d.json"),load("fragment-audience.json")
ORDER_O = ["fox-news","abc-news","nbc-news","cnn","cbs-news","ms-now","associated-press","pbs","bbc-news","npr","new-york-times","usa-today","wall-street-journal","washington-post","new-york-post","politico","newsmax","reuters","the-guardian","newsweek","telemundo","univision","the-daily-wire","the-hill","the-atlantic"]
ORDER_C = ["joe-rogan","meidastouch","theo-von","shawn-ryan","tucker-carlson","megyn-kelly","benny-johnson","brian-tyler-cohen","pod-save-america","ben-shapiro"]
AUD_ALIAS = {"the-daily-wire":"daily-wire"}
outlets_by_id = {o["id"]:o for f in (f2a,f2b,f2c) for o in f["outlets"]}
outlets=[]
for oid in ORDER_O:
    o=dict(outlets_by_id[oid]); o["audience_evidence"]=aud["outlets"][AUD_ALIAS.get(oid,oid)]
    outlets.append({k:o[k] for k in ["id","name","band","type","foreign_origin","ultimate_parent","controller","control_mechanism","audience_evidence","notes"]})
creators=[]
cb={c["id"]:c for c in f2d["creators"]}
for cid in ORDER_C:
    c=dict(cb[cid]); c["audience_evidence"]=aud["creators"][cid]
    creators.append({k:c[k] for k in ["id","name","band","entity","owner_controller","independence_class","known_backers_deals","disclosure_level","audience_evidence","notes"]})
links=[]
for f in (f2a,f2b,f2c,f2d): links.extend(f["links"])
# exact-duplicate removal, preserving order
seen=set(); dedup=[]
for l in links:
    key=json.dumps(l,sort_keys=True)
    if key not in seen: seen.add(key); dedup.append(l)
links=dedup
def dump(name,data): json.dump(data,open(OUT/name,"w"),indent=2,ensure_ascii=False); open(OUT/name,"a").write("\n")
dump("outlets.json",outlets); dump("creators.json",creators); dump("links.json",links)
def aud_str(ev): return "; ".join(f"{e['metric']}: {e['value']} ({e['period']}; {e['source']})" for e in ev)
def write_csv(name,rows,fields):
    with open(OUT/name,"w",newline="") as fh:
        w=csv.DictWriter(fh,fieldnames=fields); w.writeheader()
        for r in rows: w.writerow({k:(aud_str(r[k]) if k=="audience_evidence" else r[k]) for k in fields})
write_csv("outlets.csv",outlets,["id","name","band","type","foreign_origin","ultimate_parent","controller","control_mechanism","audience_evidence","notes"])
write_csv("creators.csv",creators,["id","name","band","entity","owner_controller","independence_class","known_backers_deals","disclosure_level","audience_evidence","notes"])
write_csv("links.csv",links,["from_entity","to_entity","relationship","stake_or_amount","as_of_date","source_name","source_url","confidence","notes"])

# sources.md: parse Phase 2 research sections, group URLs by entity heading
KEYS=[("fox-news",["fox news"]),("abc-news",["abc news"]),("cbs-news",["cbs news"]),("nbc-news",["nbc news"]),("telemundo",["telemundo"]),("ms-now",["ms now"]),("univision",["univision"]),("cnn",["cnn"]),("newsmax",["newsmax"]),
("new-york-times",["new york times","nyt"]),("wall-street-journal",["wall street journal"]),("new-york-post",["new york post"]),("washington-post",["washington post"]),("usa-today",["usa today"]),("the-hill",["the hill"]),("politico",["politico"]),("newsweek",["newsweek"]),("the-atlantic",["the atlantic"]),("the-guardian",["the guardian"]),("the-daily-wire",["daily wire"]),
("associated-press",["associated press"]),("reuters",["reuters"]),("bbc-news",["bbc"]),("pbs",["pbs"]),("npr",["npr"]),
("joe-rogan",["joe rogan","rogan"]),("meidastouch",["meidas"]),("theo-von",["theo von"]),("shawn-ryan",["shawn ryan"]),("tucker-carlson",["tucker carlson"]),("megyn-kelly",["megyn kelly"]),("benny-johnson",["benny johnson"]),("brian-tyler-cohen",["brian tyler cohen"]),("pod-save-america",["pod save america","crooked"]),("ben-shapiro",["ben shapiro"])]
names={o["id"]:o["name"] for o in outlets}; names.update({c["id"]:c["name"] for c in creators})
grouped=collections.defaultdict(list); url_re=re.compile(r"https?://[^\s)>\]\"']+")
for fname in ["research-2a-broadcast-cable.md","research-2b-print-digital.md","research-2c-public-wire.md","research-2d-creators.md"]:
    current=None
    for line in open(BASE/"hidden_files"/fname,encoding="utf-8",errors="ignore"):
        if line.startswith("## "):
            h=line[3:].lower(); current=None
            for eid,keys in KEYS:
                if any(k in h for k in keys): current=eid; break
        if current:
            for u in url_re.findall(line):
                u=u.rstrip(".,;:")
                if u not in grouped[current]: grouped[current].append(u)
# union with link source URLs assigned by entity-name match in from/to
for l in links:
    blob=(l["from_entity"]+" "+l["to_entity"]).lower()
    for eid,keys in KEYS:
        if any(k in blob for k in keys):
            if l["source_url"] and l["source_url"] not in grouped[eid]: grouped[eid].append(l["source_url"])
            break
with open(OUT/"sources.md","w") as fh:
    fh.write("# Sources — U.S. political media ownership map\n\nExact URLs as recorded in the Phase 2 research files (hidden_files/research-2a–2d), grouped by outlet/creator. Audience-evidence sources (Pew, Reuters Institute, YouGov, Comscore, Nielsen, Edison, Similarweb) are named with metric and period in outlets.json/creators.json and documented in hidden_files/research-1a–1c. A URL's presence here does not upgrade its confidence level — see links.json `confidence` per claim.\n")
    for eid in ORDER_O+ORDER_C:
        fh.write(f"\n## {names[eid]} ({len(grouped[eid])} URLs)\n\n")
        for u in grouped[eid]: fh.write(f"- {u}\n")
print("outlets",len(outlets),collections.Counter(o['band'] for o in outlets))
print("creators",len(creators),collections.Counter(c['band'] for c in creators))
print("links",len(links),collections.Counter(l['relationship'] for l in links))
print("confidence",collections.Counter(l['confidence'] for l in links))
print("source URLs grouped",sum(len(v) for v in grouped.values()),"entities with zero:",[e for e in ORDER_O+ORDER_C if not grouped[e]])
