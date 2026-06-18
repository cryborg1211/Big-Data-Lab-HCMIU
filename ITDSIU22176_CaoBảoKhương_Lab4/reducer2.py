#!/usr/bin/env python3
import sys

current_store = None
max_cost = 0.0

for line in sys.stdin:
    data = line.strip().split('\t')
    if len(data) != 2:
        continue
        
    store, cost_str = data
    try:
        cost = float(cost_str)
    except ValueError:
        continue

    if current_store == store:
        if cost > max_cost:
            max_cost = cost
    else:
        if current_store is not None:
            print(f"{current_store}\t{max_cost}")
        current_store = store
        max_cost = cost

if current_store is not None:
    print(f"{current_store}\t{max_cost}")