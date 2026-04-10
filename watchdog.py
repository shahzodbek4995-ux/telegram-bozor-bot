"""
Bozor Bot Watchdog - Internet uzilganda avtomatik qayta ishga tushiradi
Ishlatish: python watchdog.py
"""
import subprocess
import time
import sys
import os
import socket
from datetime import datetime

BOT_SCRIPT = "bot.py"
CHECK_INTERVAL = 10   # har 10 soniyada internet tekshiriladi
RESTART_DELAY  = 5    # qayta ishga tushish kechikishi (soniya)

def log(msg):
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    text = f"[{now}] {msg}"
    print(text, flush=True)
    # Log faylga ham yozish
    with open("watchdog.log", "a", encoding="utf-8") as f:
        f.write(text + "\n")

def internet_ok(host="8.8.8.8", port=53, timeout=3):
    """Google DNS ga ulanish orqali internet borligini tekshiradi."""
    try:
        socket.setdefaulttimeout(timeout)
        socket.socket(socket.AF_INET, socket.SOCK_STREAM).connect((host, port))
        return True
    except socket.error:
        return False

def start_bot():
    """Botni subprocess sifatida ishga tushiradi."""
    return subprocess.Popen(
        [sys.executable, BOT_SCRIPT],
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        text=True,
        bufsize=1
    )

def main():
    log("=" * 50)
    log("🤖 Bozor Bot Watchdog ishga tushdi")
    log("=" * 50)

    proc = None
    no_internet_count = 0

    while True:
        # Internet tekshirish
        if not internet_ok():
            no_internet_count += 1
            log(f"⚠️ Internet yo'q ({no_internet_count}). Bot kutmoqda...")

            # Botni to'xtatish (agar ishlab tursa)
            if proc and proc.poll() is None:
                log("🛑 Bot to'xtatilmoqda (internet yo'q)...")
                proc.terminate()
                try:
                    proc.wait(timeout=5)
                except subprocess.TimeoutExpired:
                    proc.kill()
                proc = None

            time.sleep(CHECK_INTERVAL)
            continue

        # Internet bor
        no_internet_count = 0

        # Bot ishlamayaptimu?
        if proc is None or proc.poll() is not None:
            if proc is not None:
                exit_code = proc.poll()
                log(f"❌ Bot to'xtadi (exit code: {exit_code}). Qayta ishga tushirilmoqda...")
            else:
                log("🚀 Bot ishga tushirilmoqda...")

            time.sleep(RESTART_DELAY)
            proc = start_bot()
            log(f"✅ Bot ishga tushdi (PID: {proc.pid})")

        time.sleep(CHECK_INTERVAL)

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        log("\n🛑 Watchdog to'xtatildi.")
