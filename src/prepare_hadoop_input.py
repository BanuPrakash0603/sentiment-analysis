import argparse, csv, re
def clean(s):
    s=re.sub(r"https?://\S+|www\.\S+"," URL ",str(s))
    s=re.sub(r"@\w+"," USER ",s)
    return re.sub(r"\s+"," ",s).strip()
p=argparse.ArgumentParser()
p.add_argument("--input",required=True); p.add_argument("--output",required=True)
p.add_argument("--headerless",action="store_true")
a=p.parse_args()
with open(a.input,encoding="latin-1",newline="") as f, open(a.output,"w",encoding="utf-8",newline="") as out:
    if a.headerless:
        rows=csv.reader(f)
        for row in rows:
            if len(row)<6: continue
            label={"0":"negative","2":"neutral","4":"positive"}.get(row[0],row[0])
            date=row[2].split()[0] if row[2] else "unknown"
            out.write(f"{date}\t{label}\t{clean(row[5])}\n")
    else:
        rows=csv.DictReader(f)
        for row in rows:
            date=(row.get("date") or "unknown").split()[0]
            label=row.get("label") or row.get("sentiment") or "unknown"
            text=row.get("text") or ""
            out.write(f"{date}\t{label}\t{clean(text)}\n")
