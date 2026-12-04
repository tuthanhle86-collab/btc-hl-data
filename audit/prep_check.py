# Chuẩn bị dữ liệu HL cho check: posfull/scanlist/ws_trades/posflow từ kho data. Dùng: python3 prep_check.py <since_unix>
import json,gzip,glob,sys,os
H="/home/claude/hldata/data/";D="/home/claude/data/"
since=int(sys.argv[1])
d=json.load(gzip.open(H+"positions.json.gz"))
P=d["positions"]
with open(D+"posfull.jsonl","w") as f:
    for p in P: f.write(json.dumps(p)+"\n")
json.dump(sorted({p["vi"] for p in P}),open(D+"scanlist.json","w"))
json.dump([],open(D+"extralist.json","w")); open(D+"posextra.jsonl","w").close()
n=0;posflow={}
with open(D+"ws_trades.jsonl","w") as f:
    for fn in sorted(glob.glob(H+"flow/*.jsonl.gz")):
        for l in gzip.open(fn,"rt"):
            r=json.loads(l)
            if r["t"]<since: continue
            for a,(b,s,_) in r["w"].items():
                if b>0: f.write(json.dumps({"sz":b/70000,"px":70000,"side":"B","users":[a,"0xdead"],"time":r["t"]*1000})+"\n")
                if s>0: f.write(json.dumps({"sz":s/70000,"px":70000,"side":"A","users":["0xdead",a],"time":r["t"]*1000})+"\n")
            for a,z in (r.get("pos") or {}).items(): posflow[a]=z
            n+=1
json.dump(posflow,open(D+"posflow.json","w"))
print("positions",len(P),"asof",d["t"],"flow records",n,"wallets",len(posflow))
