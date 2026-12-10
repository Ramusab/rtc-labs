# -*- coding: utf-8 -*-
"""
Created on Mon Mar  8 21:08:32 2021
@author: Net
$list 170
$comment read button state and output on leds and console
"""
import time
from regBlockEMU import RegBlock

ip_dict = {'bridge': 0x43C00000, 'core': 0x83C10000}
profiler_addr = 0x200
sliders_addr = 0x0

ip = dict()
# create memory mappings for the 2 ip-cores
for i,key in enumerate(ip_dict):
    ip[key] = RegBlock(ip_dict[key],0x1000,'D:\\mem{:d}.bin'.format(i))

def profiler(n):
    return ip['bridge'].get_u32(profiler_addr+n)

def get_sliders():
    value = ip['core'].get_u32(sliders_addr)
    value >>= 4
    value &= 0xF
    return value

def set_pmod(val):
    ip['core'].set_u32(pmod_addr,val)

#=========================================================================
# TODO: 1) instead of sliders, read button state and output values on console and on leds
#=========================================================================
# ===== SOLUTION =====
# Register table, IP core sbus_rtc_app:
#   reg00 [3:0] buttons (R)
#   reg01 [3:0] leds    (RW, default 0xA)
#   reg0F [7:0] pmod_o  (RW)
buttons_addr = 0x0
leds_addr = 0x1

def set_leds(val):
    ip['core'].set_u32(leds_addr, val & 0xF)     # only 4 LEDs, bits [3:0]

def get_buttons():                               # stub had an unused 'val' parameter
    return ip['core'].get_u32(buttons_addr) & 0xF

# The original set pmod_addr = 0x05, but reg05 is the read-only 'identifier'
# register. pmod_o is reg0F.
pmod_addr = 0x0F
# ===== END SOLUTION =====

cnt = 0
while True:
    profiler(0)                     # dummy read from profiler register
    buttons = get_buttons()
    set_pmod(buttons)
    set_leds(buttons)               # LED n lights while BTN n is pressed
    deltatime = profiler(0)         # time difference since dummy read
    if (cnt % 10) == 0:
        print('buttons = {:X} ({:04b})   loop body = {:.1f} us   \r'.format(
              buttons, buttons, deltatime / 100), end='', flush=True)
    cnt += 1
    time.sleep(0.1)
