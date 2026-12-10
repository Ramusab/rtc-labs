# -*- coding: utf-8 -*-
"""
Created on Mon Mar  8 21:08:32 2021
@author: Net
$list 153
$comment Access the buzzer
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
# TODO: 1) print out the buzzer frequency
#===================================================
# ===== SOLUTION =====
# Register table, IP core sbus_rtc_app:
#   reg09 [1:0] buzzer_select  0 = DDS, 1 = controlled by register, 2 = morse code
#   reg09 [4]   buzzer_reg     buzzer on/off when buzzer_select = 1
#
# With buzzer_select = 1 the software itself is the oscillator: every loop
# iteration toggles bit 4. One full square-wave period = ON + OFF = 2 loop
# iterations, therefore
#       f_buzzer = 1 / (2 * T_loop)
# With sleep(0.001), T_loop is a bit above 1 ms -> f slightly below 500 Hz,
# and it wobbles with the loop jitter (you can hear it).
buzzer_addr = 0x09
cnt = 0
buzzer_state = 0
buzzer_select = 1
sum_ms = 0.0

profiler(0)                                   # dummy read from profiler register
while True:
    buzzer_state = 1-buzzer_state
    buzzer_reg = (buzzer_state << 4) + buzzer_select
    ip['core'].set_u32(buzzer_addr,buzzer_reg)      # write value to buzzer register
    deltatime = profiler(0) / 100000                # loop iteration time in ms
    sum_ms += deltatime
    cnt += 1
    if (cnt % 1000) == 0:
        t_avg_ms = sum_ms / 1000                    # average over the last 1000 loops
        f_now = 1000.0 / (2 * deltatime) if deltatime > 0 else 0.0            # from the last iteration only
        f_avg = 1000.0 / (2 * t_avg_ms)             # 1/(2T), T in ms -> Hz
        print('Loop iteration time = {:.3f} ms   buzzer frequency = {:.1f} Hz '
              '(avg over 1000 loops: {:.1f} Hz)'.format(deltatime, f_now, f_avg))
        sum_ms = 0.0
    sleeptime = 0.001
    time.sleep(sleeptime)

# For comparison, buzzer_select = 0 (DDS in hardware) gives a jitter-free tone:
#   reg13 [26:0] buzzer_fcw,  f = fcw * 100e6 / 2**27   (fcw = 1342 -> 1 kHz)
#   e.g. ip['core'].set_u32(0x13, 1342); ip['core'].set_u32(0x09, 0)
# ===== END SOLUTION =====
