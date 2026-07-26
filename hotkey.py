from pynput import keyboard
from translator_service import translate_clipboard
from keyboard_control import copy_text, paste_text


def on_activate():

    copy_text()

    translate_clipboard()

    paste_text()

def start_hotkey():
    print("Starting hotkey listener")

    with keyboard.GlobalHotKeys({
        '<cmd>+<shift>+x': on_activate
    }) as h:
        h.join()