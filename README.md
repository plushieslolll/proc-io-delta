# proc-io-delta

Measure Linux process disk read and write counters between two snapshots.

Concatenate two snapshots of /proc/PID/io for the same running process. Pass elapsed seconds. These are kernel accounting counters.

## Try it

Requires Python 3.10+ with no third-party packages. Run from the downloaded repository.

```sh
python3 proc-io-delta.py 5 < example.txt
```

```text
read_bytes 1.00 KiB/s
write_bytes 2.00 KiB/s
```

Replace example.txt with your own input or pipe text to the script.

## Test

Run `python3 test_cli.py` to check the command line examples.
