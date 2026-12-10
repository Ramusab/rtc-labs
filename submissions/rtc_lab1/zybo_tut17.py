# -*- coding: utf-8 -*-
"""
Created on Mon Mar  8 21:08:32 2021
@author: Net
$list 120
$comment Dictionary example with Ip-Cores using RegBlock
"""
import time
from regBlockEMU import RegBlock

ip_dict = {'bridge': 0x43C00000, 'core': 0x83C10000}

ip = dict()
for i,key in enumerate(ip_dict):
    ip[key] = RegBlock(ip_dict[key],0x1000,'D:\\mem{:d}.bin'.format(i))

print(ip)
ip['bridge'].set_u32(0x1,0x12345678)    # write 0x12345678 to register addr 0x1

for i in range(10):
    print('{:08X}'.format(ip['bridge'].get_u32(0x1)))
    time.sleep(0.1)

timestamp = []
for i in range(10):
    timestamp.append(ip['bridge'].get_u32(0x1))
    time.sleep(0.1)

delta = []
for i in range(len(timestamp)-1):
    print(i,timestamp[i])
    delta.append(timestamp[i+1]-timestamp[i])
print(delta)

#=========================================================
# TODO: 1) analyze the results of the measurements
#       2) determine the max. and min. delta time
#=========================================================
# ===== SOLUTION =====
# 2)
print('\nmin. delta = {}   max. delta = {}'.format(min(delta), max(delta)))

# 1) Analysis
# Measured on the Zybo (10 Dec 2026): every read of bridge reg 0x1 returns
# 0x00000000, although 0x12345678 was written just before. So:
#   - the write has no effect: reg 0x1 of axi_dma_bridge is read-only or not
#     implemented (unmapped register addresses typically read back as 0),
#   - its value never changes, so all deltas are 0: it is NOT a timer and the
#     "timestamps" read from it carry no time information.
# Lesson: always verify a register write by reading it back, and check the
# register map before treating a register as RW. The real time-stamp source
# is the profiler register at 0x200 -> zybo_tut18.py
written = 0x12345678
readback = timestamp[0]
if readback == written:
    print('read-back 0x{:08X} == written value -> reg 0x1 is a RW storage register'.format(readback))
else:
    print('read-back 0x{:08X} != written 0x{:08X} -> write ignored, reg 0x1 is '
          'read-only / not implemented'.format(readback, written))
if min(delta) == 0 and max(delta) == 0:
    print('All deltas are 0 -> the value never changes, reg 0x1 is not a time base.')
else:
    print('Deltas are non-zero -> reg 0x1 changes between reads '
          '(it behaves like a counter/timer).')
# ===== END SOLUTION =====

while True:
    time.sleep(1)
