from clipboard import get_clipboard_text, set_clipboard_text
from translator import translate_text
from detector import detect_language


def translate_clipboard():
    text = get_clipboard_text()

    print("Clipboard content:", text)

    direction = detect_language(text)

    print("Direction:", direction)

    translated_text = translate_text(text, direction)

    print("Translated:", translated_text)

    set_clipboard_text(translated_text)