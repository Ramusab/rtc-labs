# -*- coding: utf-8 -*-
"""
Created on Mon Mar  8 21:08:32 2021
@author: Net
$list 130
$comment RegBlock example with dma bridge - reading profiler time stamps
"""
import time
from regBlockEMU import RegBlock

ip_dict = {'bridge': 0x43C00000, 'core': 0x83C10000}

ip = dict()
for i,key in enumerate(ip_dict):
    ip[key] = RegBlock(ip_dict[key],0x1000,'D:\\mem{:d}.bin'.format(i))

print(ip)
ip['bridge'].set_u32(0x1,0x12345678)

# get profiler register value, timetick in multiples of clk cycles = 10ns
reg_addr = 0x200
timestamps = []
for i in range(10):
    timestamps.append(ip['bridge'].get_u32(reg_addr))
    time.sleep(0.1)

# sleep time is 100ms --> explain the actual measured timestamps!!!
print(timestamps)

# convert timestamps to ms
# timestamp is given in 10ns steps
print('List of timestamps from profiler register 0x200 in IP-core "dma_axi_bridge":')
for item in timestamps:
    print('{} ms'.format(item/100000))

#=============================================================================
#
# TODO: determine the min, max and average delta times of the for-loop iterations in usec
#=============================================================================
# ===== SOLUTION =====
TICKS_PER_US = 100          # 100 MHz profiler clock -> 10 ns/tick -> 100 ticks/us
NOMINAL_TICKS = 0.1 * 1e8   # time.sleep(0.1) = 100 ms = 10,000,000 ticks

def loop_deltas(values, nominal):
    """Return one delta (in ticks) per loop iteration.

    The profiler register returns the time elapsed SINCE THE PREVIOUS READ
    (that is how tut20/tut20a use it: dummy read, action, read = duration).
    Then every value except the first already IS a loop delta.
    The first value is the time since whoever read the register before this
    script started, so it is meaningless and is dropped.

    Safety net: if the register turns out to be a free-running counter
    instead, consecutive values must be subtracted (with 32-bit wrap-around).
    We pick the interpretation that gives deltas near the nominal sleep time.
    """
    candidates = values[1:]
    if all(0.5*nominal < v < 2*nominal for v in candidates):
        return candidates, 'time since previous read'
    diffs = [(b - a) & 0xFFFFFFFF for a, b in zip(values, values[1:])]
    return diffs, 'free-running counter (consecutive differences)'

deltas, mode = loop_deltas(timestamps, NOMINAL_TICKS)
deltas_us = [d / TICKS_PER_US for d in deltas]

print('\nprofiler interpreted as: ' + mode)
print('loop deltas [us]:', ['{:.1f}'.format(d) for d in deltas_us])
print('min  = {:10.1f} us'.format(min(deltas_us)))
print('max  = {:10.1f} us'.format(max(deltas_us)))
print('mean = {:10.1f} us'.format(sum(deltas_us) / len(deltas_us)))
print('mean overhead vs. 100000 us sleep = {:.1f} us'.format(
      sum(deltas_us) / len(deltas_us) - 100000))

# Explanation of "sleep is 100 ms, but the measured time is not 100 ms":
#  - time.sleep() only guarantees AT LEAST the requested time. The Linux
#    scheduler wakes the process on the next timer tick / when the CPU is free.
#  - Each iteration also executes Python code: list.append, the register read
#    via mmap + struct.unpack, the loop itself (interpreted, ~us each on the
#    650 MHz Cortex-A9).
#  -> every iteration is 100 ms + some 10..100s of us, and it varies (jitter).
#     Debian 9 here is NOT a real-time OS, so there is no upper bound.
# ===== END SOLUTION =====

while True:
    time.sleep(1)
