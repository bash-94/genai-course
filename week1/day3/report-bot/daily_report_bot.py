"""Daily report bot for Windows - Week 1 Day 3 (PyAutoGUI)

Chrome -> copy the Chennai weather -> Excel row -> save -> screenshot.
Setup: pip install pyautogui pyperclip pillow
Do not touch the mouse or keyboard while it runs.
Emergency stop: push the mouse into the top-left corner of the screen.
"""
import sys
import time
from datetime import datetime
from pathlib import Path

import pyautogui
import pyperclip

pyautogui.FAILSAFE = True
pyautogui.PAUSE = 0.5

WEATHER_URL = "https://wttr.in/Chennai?m&format=3"   # one line: city and temperature
COMMENT = "Good for outdoor activities"            # change this to your own comment


def wait_for_window(text, app, timeout=30):
    """Wait for a window of this app with this text in its title, then focus it.

    Checking both stops the bot from typing into another open Chrome window.
    """
    end = time.time() + timeout
    while time.time() < end:
        windows = [w for w in pyautogui.getAllWindows()
                   if text in w.title and w.title.endswith(app)]
        if windows:
            try:
                windows[0].activate()
            except Exception:
                pass    # Windows sometimes reports an error even when it worked
            time.sleep(1)
            return
        time.sleep(0.5)
    sys.exit(f"Stopped: no {app} window with '{text}' after {timeout} seconds.")


def run_program(command):
    """Open something with Win+R, like a person would."""
    pyautogui.hotkey("win", "r")
    time.sleep(1)
    paste(command)
    pyautogui.press("enter")


def paste(text):
    pyperclip.copy(text)
    pyautogui.hotkey("ctrl", "v")


def copy_weather():
    """Select the page and copy it, retrying while the page is still loading."""
    for _ in range(10):
        pyperclip.copy("")
        pyautogui.hotkey("ctrl", "a")
        pyautogui.hotkey("ctrl", "c")
        text = pyperclip.paste().strip()
        if "°" in text:
            return text.splitlines()[0]
        time.sleep(2)
    sys.exit("Stopped: could not read the weather from the page.")


def main():
    now = datetime.now()
    folder = Path(__file__).resolve().parent
    excel_file = folder / f"daily_report_{now:%Y-%m-%d}.xlsx"
    picture = folder / f"daily_report_{now:%Y-%m-%d}.png"
    if excel_file.exists():
        sys.exit(f"{excel_file.name} already exists. Delete it to run again today.")

    print("Step 1: open Chrome and copy the weather")
    run_program(f'chrome --new-window "{WEATHER_URL}"')
    wait_for_window("wttr.in", "Google Chrome")
    weather = copy_weather()
    print("  copied:", weather)

    print("Step 2: open Excel with a blank workbook")
    run_program("excel /e")
    wait_for_window("", "Excel")
    time.sleep(3)
    pyautogui.hotkey("ctrl", "n")
    wait_for_window("Book", "Excel")

    print("Step 3: write the row")
    rows = [
        ["Date & time", "Weather", "Comment"],
        [f"{now:%Y-%m-%d %H:%M}", weather, COMMENT],
    ]
    paste("\n".join("\t".join(row) for row in rows))
    time.sleep(1)
    for key in ("alt", "h", "o", "i"):    # Home > Format > AutoFit Column Width
        pyautogui.press(key)
    time.sleep(1)

    print("Step 4: save the file")
    pyautogui.press("f12")
    time.sleep(2)
    pyautogui.hotkey("ctrl", "a")
    paste(str(excel_file))
    pyautogui.press("enter")
    time.sleep(3)

    print("Step 5: take the screenshot")
    pyautogui.screenshot(str(picture))
    if excel_file.exists():
        print("Done:", excel_file.name, "and", picture.name)
    else:
        print("The Excel file was not saved. Check the screenshot to see why.")


if __name__ == "__main__":
    main()
