from dictionary_loader import load_dictionary
from spellchecker import suggest

DICT_FILE = "data/words.txt"

dictionary = load_dictionary(DICT_FILE)

print("Spell Checker Ready\n")

while True:

    word = input("Enter word (or 'exit'): ").lower()

    if word == "exit":
        break

    suggestions = suggest(word, dictionary)

    if suggestions[0] == word:
        print("✔ Correct spelling\n")
    else:
        print("Suggestions:")
        for s in suggestions:
            print("-", s)

    print()