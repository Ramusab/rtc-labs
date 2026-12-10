# -*- coding: utf-8 -*-
"""
Created on Thu Mar 11 23:20:19 2021
@author: Net
$list 180
$comment matplotlib demo - display image - X11 output on ZYBO
"""
import os
import matplotlib
if os.name == 'posix':
    matplotlib.use('TkAgg')
import matplotlib.pyplot as plt
from matplotlib import image
from matplotlib import pyplot as plt

# load image as pixel array
image = image.imread('python_logo.png')
# summarize shape of the pixel array
print(image.dtype)
print(image.shape)
# display the array of pixels as an image
# (original: plt.imshow(image); plt.show() -> blocks until the window is closed.
#  The solution below needs the window to stay open, so it is shown non-blocking.)

#=======================================================================
#
# TODO: add a function to plot the image, when a ZYBO button is pressed
#
#=======================================================================
# ===== SOLUTION =====
# Needs X11 forwarding (PuTTY "Enable X11 forwarding" / ssh -X) AND root for
# /dev/mem. sudo drops the X11 credentials, so start it like this on the Zybo:
#   sudo XAUTHORITY=$HOME/.Xauthority DISPLAY=$DISPLAY python3 zybo_tut23.py
#
# Design: ONE figure window stays open for the whole program and is redrawn
# in place on every button press. Closing a Tk window and opening a new one
# from the same program is fragile in the matplotlib 3.3 on the Zybo
# ("TclError: application has been destroyed"), so we avoid it, and if the
# user closes the window anyway, the error is caught and a fresh window is
# opened on the next press.
import time
import signal
from tkinter import TclError
from regBlockEMU import RegBlock

ip_dict = {'bridge': 0x43C00000, 'core': 0x83C10000}
buttons_addr = 0x0                      # reg00 [3:0] buttons

ip = dict()
for i,key in enumerate(ip_dict):
    ip[key] = RegBlock(ip_dict[key],0x1000,'D:\\mem{:d}.bin'.format(i))

def get_buttons():
    return ip['core'].get_u32(buttons_addr) & 0xF

def discard_figures():
    """Forget figures whose window was closed by the user."""
    try:
        plt.close('all')
    except TclError:
        pass

def plot_image(img, title):
    """Draw img into figure 1. Re-uses the open window; reopens it if it was closed."""
    for attempt in range(2):
        try:
            plt.figure(1)
            plt.clf()
            plt.imshow(img)
            plt.title(title)
            plt.draw()
            plt.pause(0.001)            # let Tk actually render the window
            return
        except TclError:                # window was closed -> start over once
            discard_figures()
    print('could not open a plot window (is X11 forwarding active?)')

def gui_sleep(seconds):
    """Keep the plot window responsive while waiting; plain sleep if no window."""
    try:
        if plt.get_fignums():
            plt.pause(seconds)
        else:
            time.sleep(seconds)
    except TclError:                    # user closed the window
        discard_figures()
        time.sleep(seconds)

plt.ion()                               # interactive mode: drawing does not block
plot_image(image, 'python_logo.png - press a ZYBO button')
print('press a ZYBO button to plot the image again, CTRL-C to quit')

# Ctrl+C: Tk swallows KeyboardInterrupt while its event loop runs inside
# plt.pause(), so catch SIGINT ourselves and leave the loop cleanly.
stop = []
signal.signal(signal.SIGINT, lambda signum, frame: stop.append(True))

previous = get_buttons()
while not stop:
    buttons = get_buttons()
    pressed = buttons & ~previous       # rising edges only: 0 -> 1 transitions
    previous = buttons
    if pressed:
        print('button(s) {:04b} pressed -> plotting'.format(pressed))
        plot_image(image, 'BTN mask {:04b} pressed at {}'.format(
                   pressed, time.strftime('%H:%M:%S')))
    gui_sleep(0.05)                     # 50 ms polling: no missed button presses

print('\nstopped')
discard_figures()

# Why edge detection: polling the raw level would re-plot every 50 ms for
# as long as the button is held down. Comparing with the previous sample
# triggers exactly once per press.
# ===== END SOLUTION =====
