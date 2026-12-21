#!/usr/bin/env python3
"""Measure Linux process disk read and write counters between two snapshots"""
import json
import math
import sys

jsonl = sys.argv[1:2] == ['--jsonl']
if jsonl:
    del sys.argv[1]

if sys.argv[1:] in (["-h"], ["--help"]):
    print("Usage: python3 proc-io-delta.py [--jsonl] ELAPSED_SECONDS")
    print(__doc__)
    print('Use --jsonl first for one JSON object per result.')
    print('Concatenate two snapshots of /proc/PID/io for the same running process. Pass elapsed seconds. These are kernel accounting counters.')
    print('Example: python3 proc-io-delta.py 5 < example.txt')
    sys.exit(0)

if len(sys.argv) != 2:
    sys.exit('Provide one interval in seconds')
try:
    seconds = float(sys.argv[1])
except ValueError:
    sys.exit('Invalid interval')
if not math.isfinite(seconds) or seconds <= 0:
    sys.exit('Provide a positive interval in seconds')
values = {'read_bytes':[], 'write_bytes':[]}
for line in sys.stdin:
    key, _, value = line.partition(':')
    if key in values:
        try:
            counter = int(value)
        except ValueError:
            sys.exit(f'Invalid {key} counter')
        if counter < 0:
            sys.exit(f'Negative {key} counter')
        values[key].append(counter)
for key,pair in values.items():
    if len(pair)!=2 or pair[1]<pair[0]:
        sys.exit('Need two increasing snapshots for the same process')
for key, pair in values.items():
    if jsonl:
        print(json.dumps({
            'counter': key,
            'delta_bytes': pair[1]-pair[0],
            'interval_seconds': seconds,
        }, allow_nan=False))
    else:
        print(f'{key} {(pair[1]-pair[0])/seconds/1024:.2f} KiB/s')
