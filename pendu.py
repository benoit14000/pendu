#!/usr/bin/env python3
"""
pendu.py - Jeu du pendu (terminal)
Python 3.x
"""

import random
import string

WORDLIST = [
    "python", "ordinateur", "developpeur", "montagne", "avion",
    "programme", "chatgpt", "internet", "pendu", "voiture"
]

HANGMANPICS = [
    """
     +---+
     |   |
         |
         |
         |
         |
    =======""",
    """
     +---+
     |   |
     O   |
         |
         |
         |
    =======""",
    """
     +---+
     |   |
     O   |
     |   |
         |
         |
    =======""",
    """
     +---+
     |   |
     O   |
    /|   |
         |
         |
    =======""",
    """
     +---+
     |   |
     O   |
    /|\\  |
         |
         |
    =======""",
    """
     +---+
     |   |
     O   |
    /|\\  |
    /    |
         |
    =======""",
    """
     +---+
     |   |
     O   |
    /|\\  |
    / \\  |
         |
    ======="""
]

MAX_ERRORS = len(HANGMANPICS) - 1


def choose_word(wordlist):
    return random.choice(wordlist).lower()


def display_state(secret, guessed_letters, errors):
    # mot avec _ et lettres découvertes
    revealed = " ".join(c if c in guessed_letters else "_" for c in secret)
    print(HANGMANPICS[errors])
    print("\nMot :", revealed)
    print(f"Lettres proposées : {' '.join(sorted(guessed_letters))}")
    print(f"Erreurs : {errors}/{MAX_ERRORS}\n")


def get_guess(guessed_letters):
    while True:
        guess = input("Propose une lettre (ou tape 'mot' pour deviner le mot entier) > ").strip().lower()
        if not guess:
            print("Entrée vide — recommence.")
            continue
        if guess == "mot":
            whole = input("Devine le mot complet > ").strip().lower()
            if whole:
                return whole
            else:
                print("Mot vide — recommence.")
                continue
        if len(guess) != 1:
            print("Propose une seule lettre (ou 'mot').")
            continue
        if guess not in string.ascii_lowercase:
            print("Propose une lettre (a-z).")
            continue
        if guess in guessed_letters:
            print("Tu as déjà proposé cette lettre.")
            continue
        return guess


def play_round(wordlist):
    secret = choose_word(wordlist)
    guessed = set()
    errors = 0

    while True:
        display_state(secret, guessed, errors)

        guess = get_guess(guessed)

        # si le joueur a tenté de deviner le mot complet
        if len(guess) > 1:
            if guess == secret:
                print("\nBravo ! Tu as deviné le mot entier :", secret)
                return True
            else:
                errors += 1
                print("Mauvais mot.")
        else:
            guessed.add(guess)
            if guess not in secret:
                errors += 1
                print(f"La lettre '{guess}' n'est pas dans le mot.")
            else:
                print(f"Bien joué — la lettre '{guess}' est dans le mot !")

        # victoire ?
        if all(c in guessed for c in secret):
            print("\nFélicitations — tu as trouvé le mot :", secret)
            return True

        # défaite ?
        if errors >= MAX_ERRORS:
            print(HANGMANPICS[errors])
            print("\nDommage — tu as été pendu ! Le mot était :", secret)
            return False


def main():
    print("=== Jeu du Pendu ===\n")
    # Option : charger une liste externe si souhaité
    wordlist = WORDLIST.copy()

    while True:
        result = play_round(wordlist)
        again = input("\nRejouer ? (o/n) > ").strip().lower()
        if not again or again[0] != "o":
            print("Merci d'avoir joué — à bientôt !")
            break


if __name__ == "__main__":
    main()
