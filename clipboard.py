import pyperclip
import time


def get_clipboard_text():
    return pyperclip.paste()

def set_clipboard_text(text):
    pyperclip.copy(text)

if __name__ == "__main__":
        text = get_clipboard_text()

        print(text)


        print("Clipboard changed")

