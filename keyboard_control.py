from pynput.keyboard import Controller, Key
import time

keyboard = Controller()


def copy_text():
    time.sleep(0.5)

    with keyboard.pressed(Key.cmd):
        keyboard.press('c')
        keyboard.release('c')

    time.sleep(0.5)


def paste_text():
    with keyboard.pressed(Key.cmd):
        keyboard.press('v')
        keyboard.release('v')

    time.sleep(0.2)