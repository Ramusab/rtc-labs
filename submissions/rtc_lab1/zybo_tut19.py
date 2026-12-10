# -*- coding: utf-8 -*-
"""
Created on Mon Mar  8 21:08:32 2021
@author: Net
$list 140
$comment Determine runtime jitter of for-loop with profiler register
"""
import time
from regBlockEMU import RegBlock

ip_dict = {'bridge': 0x43C00000, 'core': 0x83C10000}
profiler_addr = 0x200

ip = dict()
for i,key in enumerate(ip_dict):
    ip[key] = RegBlock(ip_dict[key],0x1000,'D:\\mem{:d}.bin'.format(i))

def profiler(n):
    return ip['bridge'].get_u32(profiler_addr+n)

# get profiler register value, timetick in multiples of clk cycles = 10ns
timestamp = []
for i in range(10):
    timestamp.append(profiler(0))
    time.sleep(0.1)

print(timestamp)

#===================================================
# TODO: 1) Determine the runtime jitter of the for-loop
#===================================================
# ===== SOLUTION =====
import math

TICKS_PER_US = 100            # 10 ns per tick
NOMINAL_US = 100000.0         # time.sleep(0.1)

def loop_deltas(values, nominal_ticks):
    """Per-iteration deltas in ticks (see zybo_tut18.py for the reasoning)."""
    candidates = values[1:]                     # 1st value: time before script
    if all(0.5*nominal_ticks < v < 2*nominal_ticks for v in candidates):
        return candidates                       # register = time since last read
    return [(b - a) & 0xFFFFFFFF for a, b in zip(values, values[1:])]

def jitter_report(deltas_us, nominal_us, title):
    n = len(deltas_us)
    mean = sum(deltas_us) / n
    std = math.sqrt(sum((d - mean)**2 for d in deltas_us) / n)
    print('\n--- {} ({} iterations) ---'.format(title, n))
    print('nominal period      : {:10.1f} us'.format(nominal_us))
    print('min / max           : {:10.1f} / {:.1f} us'.format(min(deltas_us), max(deltas_us)))
    print('mean                : {:10.1f} us  (offset {:+.1f} us)'.format(mean, mean - nominal_us))
    print('peak-to-peak jitter : {:10.1f} us   (max - min)'.format(max(deltas_us) - min(deltas_us)))
    print('RMS jitter (std dev): {:10.1f} us'.format(std))

deltas_us = [d / TICKS_PER_US for d in loop_deltas(timestamp, NOMINAL_US * TICKS_PER_US)]
jitter_report(deltas_us, NOMINAL_US, 'for-loop with sleep(0.1)')

# Definitions used:
#   offset (latency)   = mean - nominal: systematic, the same every iteration
#                        (Python overhead + scheduler wake-up delay)
#   peak-to-peak jitter = max - min: the spread around that mean, the part a
#                        real-time system must bound. Linux without PREEMPT_RT
#                        gives no guarantee; try loading the CPU with
#                        `sha1sum /dev/zero &` (see lab setup) and run again.
#   With only 9 samples this is a rough estimate. Increase range(10) to
#   range(100) or more for a meaningful jitter figure.
# ===== END SOLUTION =====

cnt = 0
while True:
    ip['core'].set_u32(0x5,cnt)
    cnt += 1
    time.sleep(0.001)
