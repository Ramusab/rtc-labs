#!/usr/bin/env bash
# Sync lab folders between this Git repo and the Zybo (Mac / Linux / WSL).
#
#   ./zybo_sync.sh push rtc_lab1   repo  -> Zybo  (backs up the Zybo folder once)
#   ./zybo_sync.sh pull rtc_lab1   Zybo  -> repo  (copy of the work folder for submission)
#   ./zybo_sync.sh run  rtc_lab1 zybo_tut0.py   run a script on the Zybo (with X11)
#
# Never deletes anything on either side (no --delete).
set -euo pipefail

ZYBO="debian@192.168.1.103"
HERE="$(cd "$(dirname "$0")" && pwd)"
cmd="${1:-}"; lab="${2:-}"

[[ -z "$cmd" || -z "$lab" ]] && { sed -n '2,8p' "$0"; exit 1; }

case "$cmd" in
  push)
    # one-time backup of the original folder on the Zybo
    ssh "$ZYBO" "[ -d ${lab}_orig ] || cp -r ${lab} ${lab}_orig 2>/dev/null || true"
    rsync -av --exclude='__pycache__/' --exclude='.DS_Store' \
          "$HERE/submissions/$lab/" "$ZYBO:$lab/"
    ;;
  pull)
    mkdir -p "$HERE/submissions/$lab"
    rsync -av --exclude='__pycache__/' --exclude='*.bin' \
          "$ZYBO:$lab/" "$HERE/submissions/$lab/"
    ;;
  run)
    script="${3:?script name missing}"
    # -Y: trusted X11 forwarding (XQuartz). sudo is needed for /dev/mem;
    # XAUTHORITY/DISPLAY are passed so matplotlib windows still reach the Mac.
    ssh -t -Y "$ZYBO" "cd $lab && sudo XAUTHORITY=\$HOME/.Xauthority DISPLAY=\$DISPLAY python3 $script"
    ;;
  *)
    sed -n '2,8p' "$0"; exit 1 ;;
esac
