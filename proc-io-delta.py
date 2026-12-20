#!/usr/bin/env python3
"""Measure Linux process disk read and write counters between two snapshots"""
import sys

if sys.argv[1:] in (["-h"], ["--help"]):
    print("Usage: python3 proc-io-delta.py ELAPSED_SECONDS")
    print(__doc__)
    print('Concatenate two snapshots of /proc/PID/io for the same running process. Pass elapsed seconds. These are kernel accounting counters.')
    print('Example: python3 proc-io-delta.py 5 < example.txt')
    sys.exit(0)

seconds = float(sys.argv[1])
if not seconds > 0:
    sys.exit('Provide a positive interval in seconds')
values = {'read_bytes':[], 'write_bytes':[]}
for line in sys.stdin:
    key, _, value = line.partition(':')
    if key in values:
        values[key].append(int(value))
for key,pair in values.items():
    if len(pair)!=2 or pair[1]<pair[0]:
        sys.exit('Need two increasing snapshots for the same process')
    print(f'{key} {(pair[1]-pair[0])/seconds/1024:.2f} KiB/s')
