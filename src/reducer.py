#!/usr/bin/env python3
import sys
current=None; total=0
for line in sys.stdin:
    key,count=line.rstrip("\n").rsplit("\t",1)
    n=int(count)
    if current is not None and key!=current:
        print(f"{current}\t{total}")
        total=0
    current=key; total+=n
if current is not None: print(f"{current}\t{total}")
