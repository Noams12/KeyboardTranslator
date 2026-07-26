from pynput import keyboard
from translator_service import translate_clipboard
from keyboard_control import copy_text, paste_text


def on_activate():
    print("Hotkey pressed")

    copy_text()
    print("Copy done")

    translate_clipboard()
    print("Translation done")

    paste_text()
    print("Paste done")

def start_hotkey():
    print("Starting hotkey listener")

    with keyboard.GlobalHotKeys({
        '<cmd>+<shift>+t': on_activate
    }) as h:
        h.join()