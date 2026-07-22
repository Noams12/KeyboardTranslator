from translator import translate_text
from detector import detect_language

def main():
    print("Welcome to Keyboard Translator!")

    text = input("Enter text: ")
    language = detect_language(text)

    if language == "hebrew":
        direction= "hebrew_to_english"
    else :
        direction= "english_to_hebrew"

    translated = translate_text(text, direction)

    print("translated text: ")
    print(translated)

if __name__ == "__main__":
    main()
