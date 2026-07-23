from clipboard import get_clipboard_text, set_clipboard_text
from translator import translate_text
from detector import detect_language


def translate_clipboard():
    text = get_clipboard_text()


    direction = detect_language(text)


    translated_text = translate_text(text, direction)


    set_clipboard_text(translated_text)
if __name__ == "__main__":
    translate_clipboard()
    print("Translation completed")
