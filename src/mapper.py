#!/usr/bin/env python3
import sys
for line in sys.stdin:
    parts=line.rstrip("\n").split("\t",2)
    if len(parts)<3: continue
    date,label,_text=parts
    print(f"{date}\t{label}\t1")
