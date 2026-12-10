# -*- coding: utf-8 -*-
"""
Created on Mon Mar  8 21:08:32 2021
@author: Net
$list 150
$comment Determine min/max/average times to access pmod pins
"""
import time
from regBlockEMU import RegBlock

ip_dict = {'bridge': 0x43C00000, 'core': 0x83C10000}
profiler_addr = 0x200

ip = dict()
# create memory mappings for the 2 ip-cores
for i,key in enumerate(ip_dict):
    ip[key] = RegBlock(ip_dict[key],0x1000,'D:\\mem{:d}.bin'.format(i))

def profiler(n):
    return ip['bridge'].get_u32(profiler_addr+n)

#===================================================
# TODO: 1) for 1000 write operations to the pmod, determine min, max and average times
#       2) print the results
#===================================================
# ===== SOLUTION =====
# Register table, IP core sbus_rtc_app:
#   reg0F [7:0] pmod_o          8-bit output on PmodJC
#   reg0F [8]   pmod_o_select   0 = pmod_o, 1 = debug outputs
pmod_addr = 0x0F
TICKS_PER_US = 100            # profiler: 10 ns per tick
N = 1000

def stats(values):
    return min(values), max(values), sum(values) / len(values)

cnt = 0
samples = []        # FPGA profiler, 10 ns ticks
sw_samples = []     # CPU clock time.perf_counter(), seconds (cross-check)
while True:
    profiler(0)                                   # dummy read: restarts the measurement
    t0 = time.perf_counter()
    ip['core'].set_u32(pmod_addr, cnt & 0xFF)     # write counter value to PMOD
    t1 = time.perf_counter()
    deltatime = profiler(0)                       # ticks since the dummy read
    samples.append(deltatime)
    sw_samples.append(t1 - t0)
    cnt += 1

    # IMPORTANT: mask with 0xFF. Writing cnt unmasked would set bit 8
    # (pmod_o_select) as soon as cnt >= 256 and switch PmodJC to the debug
    # outputs, so the counter would "disappear" from the pins.

    if len(samples) == N:
        hw = stats([v / TICKS_PER_US for v in samples])
        sw = stats([v * 1e6 for v in sw_samples])
        print('{} PMOD writes  profiler: min {:6.2f} max {:8.2f} avg {:7.2f} us | '
              'perf_counter: min {:5.2f} max {:7.2f} avg {:5.2f} us'.format(N, *(hw + sw)))
        samples = []                              # next block of 1000
        sw_samples = []
    time.sleep(0.001)

# What is measured:
#  profiler     : time between the two profiler reads = one Python call of
#                 set_u32() (index*4, struct.pack, mmap slice assignment, one
#                 AXI write) PLUS the Python overhead of the profiler() call.
#  perf_counter : the set_u32() call alone, timed with the CPU's clock.
# The AXI bus write itself is ~10s of ns; almost everything is interpreter
# overhead. Occasional large maxima = preemption by other Linux activity.
#
# Observation on the lab Zybo (10 Dec 2026): the first run gave ~23 us
# (profiler) for ~18 s, then the profiler suddenly reported ~1100 us (= the
# whole loop period incl. sleep(0.001)) with some 0 values. A direct test
# (reads with 0 / 0.5 s / 0.2 s pauses) showed the register then reported
# each interval ONE READ LATE, and a 0 on the first read after a pause.
# With such a lag the "dummy read / write / read" pattern measures the
# previous loop gap instead of the write. tut18/tut19 are unaffected because
# all their intervals are equal (a one-read shift changes nothing).
# The perf_counter column does not depend on the FPGA profiler and stays
# valid either way.
# ===== END SOLUTION =====
