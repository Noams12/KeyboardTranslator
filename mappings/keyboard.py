hebrew_to_english ={
    "א": "t",
    "ב": "c",
    "ג": "d",
    "ד": "s",
    "ה": "v",
    "ו": "u",
    "ז": "z",
    "ח": "j",
    "ט": "y",
    "י": "h",
    "כ": "f",
    "ל": "k",
    "מ": "n",
    "נ": "b",
    "ס": "x",
    "ע": "g",
    "פ": "p",
    "צ": "m",
    "ק": "e",
    "ר": "r",
    "ש": "a",
    "ת": ",",
    "ך": "l",
    "ץ":".",
    "ם":"o",
    "ן":"i",
    "׳":"w",
    "/":"q",
    "ף":";",
    "?":"?",
    "<":">",
    ">":"<",

}

english_to_hebrew = {}

for key, value in hebrew_to_english.items():
    english_to_hebrew[value] = key


def create_mapping():
    pass
