import ctypes
import ctypes.util
import pyautogui
import random
import sys
import time
import threading
from datetime import datetime

active = False
is_terminated = False

COMMANDS = "Commands:\n - 'start'\n - 'stop'\n - 'terminate': Kill all threads\nHappy XP Farming, remember to stay tabbed into Fortnite (fullscreened please)!"

def log_with_time(message):
    print(f"{datetime.now().strftime('[(%Y-%m-%d) %H:%M:%S]')} {message}")

def auto_click():
    while not is_terminated:
        if not active:
            time.sleep(0.5)
            continue

        pyautogui.click()
        log_with_time("Click")

        time.sleep(random.uniform(70, 120))

def check_input():
    global active, is_terminated
    while True:
        command = input().strip()
        if command == "stop":
            active = False
            print("End of session\n" + COMMANDS)
        elif command == "start":
            active = True
            print("Click log:")
        elif command == "terminate":
            print("Terminating all threads")
            active = False
            is_terminated = True
            break

def warn_if_no_mac_permission():
    # macOS silently drops synthetic clicks unless the terminal app has Accessibility access
    if sys.platform != "darwin":
        return
    services = ctypes.cdll.LoadLibrary(ctypes.util.find_library("ApplicationServices"))
    services.AXIsProcessTrusted.restype = ctypes.c_bool
    if not services.AXIsProcessTrusted():
        print("WARNING: clicks will be ignored. Allow your terminal app (VS Code/Terminal) under\n"
              "System Settings > Privacy & Security > Accessibility, then fully restart it.\n")

def main():
    warn_if_no_mac_permission()
    print(COMMANDS)
    threading.Thread(target=auto_click, daemon=True).start()
    check_input()

if __name__ == "__main__":
    main()
