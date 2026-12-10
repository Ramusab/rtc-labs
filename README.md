# Real-Time Computing Lab, WS 2026/27

Analram Valiyaparambil Sandeep, MSc Electronic Engineering, FH JOANNEUM

Lab submissions for the RTC lab (C. Netzberger) on the Zybo Z7-10.

## Structure

```
submissions/
  rtc_lab1/   Python tutorials zybo_tut0 ... zybo_tut23 with completed TODOs
  rtc_lab2/
  rtc_lab3/
zybo_sync.sh  rsync helper: repo <-> Zybo (192.168.1.103)
```

Each `rtc_labX` folder is a copy of the corresponding work folder in
`/home/debian/` on the Zybo.

## Lab 1

Completed TODOs are marked in each script with `# ===== SOLUTION =====`.

| Script | TODO |
|---|---|
| zybo_tut0  | detect Zybo vs. PC, types of `sys.platform` / `platform.architecture()` |
| zybo_tut5  | list of non-Python files |
| zybo_tut6  | number of all files in the working directory |
| zybo_tut7  | 10 odd numbers ascending, starting from 4 |
| zybo_tut8  | steak list: sort, pop, append |
| zybo_tut9  | file sizes: extract, sort, sum |
| zybo_tut10 | first `$comment` only (plus fix of the `$list` search) |
| zybo_tut11 | inverted dictionary, save and reload |
| zybo_tut12 | file count per extension as dict and sorted list |
| zybo_tut17 | min/max delta, analysis of register 0x1 |
| zybo_tut18 | min/max/mean loop delta in us from the profiler |
| zybo_tut19 | runtime jitter of the for-loop |
| zybo_tut20 | min/max/avg time of 1000 PMOD writes (`pmod_o` = reg0F) |
| zybo_tut20a| buzzer frequency |
| zybo_tut21 | `get_buttons()` (reg00 [3:0]) |
| zybo_tut22 | buttons to console and LEDs (reg01 [3:0]) |
| zybo_tut23 | plot image on button press |

Scripts accessing the FPGA need root for `/dev/mem`:

```bash
sudo python3 zybo_tut20.py
```
