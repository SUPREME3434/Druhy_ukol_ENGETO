"""
main.py: druhý projekt do Engeto Online Python Akademie

author: Roman Pokorný
email: romanpokorny02@seznam.cz
"""
import random
import time

# globální proměnná na statistiky
statistics = []


def generate_secret():
    """Vygeneruje tajné 4místné číslo (unikátní číslice, nezačíná nulou)."""
    first_digit = random.choice("123456789")
    digits = [first_digit]
    while len(digits) < 4:
        new_digit = random.choice("0123456789")
        if new_digit not in digits:
            digits.append(new_digit)
    return "".join(digits)


def is_valid_guess(guess):
    """Ověří, jestli je vstup správný (4 číslice, nezačíná nulou, žádné duplicity)."""
    if not guess.isdigit():
        return False, "Zadej jen číslice!"
    if len(guess) != 4:
        return False, "Musíš zadat přesně 4 číslice!"
    if guess[0] == "0":
        return False, "Číslo nesmí začínat nulou!"
    if len(set(guess)) != 4:
        return False, "Číslo nesmí obsahovat duplicitní číslice!"
    return True, ""


def count_bulls_and_cows(secret, guess):
    """Vrátí počet bulls a cows."""
    bulls = 0
    cows = 0
    for i in range(4):
        if guess[i] == secret[i]:
            bulls += 1
        elif guess[i] in secret:
            cows += 1
    return bulls, cows


def play_game():
    """Spustí jednu hru Bulls and Cows a uloží statistiky."""
    print("Hi there!")
    print("-----------------------------------------------")
    print("I've generated a random 4 digit number for you.")
    print("Let's play a bulls and cows game.")
    print("-----------------------------------------------")

    secret = generate_secret()
    attempts = 0
    start_time = time.time()

    while True:
        guess = input("Enter a number: ")
        valid, error = is_valid_guess(guess)
        if not valid:
            print(error)
            continue

        attempts += 1
        bulls, cows = count_bulls_and_cows(secret, guess)

        if bulls == 4:
            end_time = time.time()
            elapsed = round(end_time - start_time, 2)

            print("-" *40)
            print(f"Correct, you've guessed the right number in {attempts} guesses!")
            print(f"Your time: {elapsed} seconds.")
            print("-" *40)
            print("That's amazing!")

            # uložíme statistiku
            statistics.append((attempts, elapsed))
            break
        else:
            bull_text = "bull" if bulls == 1 else "bulls"
            cow_text = "cow" if cows == 1 else "cows"
            print(f"{bulls} {bull_text}, {cows} {cow_text}")
            print("-" *40)


def show_statistics():
    """Vypíše statistiky všech odehraných her."""
    if not statistics:
        print("No games played yet.")
        return
    print("\nGame statistics:")
    for i, (attempts, elapsed) in enumerate(statistics, start=1):
        print(f" Game {i}: {attempts} guesses, {elapsed} seconds")


if __name__ == "__main__":
    while True:
        play_game()
        again = input("\nDo you want to play again? (y/n): ").lower()
        if again != "y":
            break

    show_statistics()
    print("\nThanks for playing, see you next time!")
