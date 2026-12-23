#!/usr/bin/env python3
"""Terminal number guessing game (small, real, runnable).
Usage: python terminal_guess_game.py
"""
import random

def main() -> int:
    secret = random.randint(1, 50)
    tries = 6
    print("Guess the number (1-50). You have 6 tries.")
    for i in range(1, tries + 1):
        raw = input(f"Try {i}/{tries}: ").strip()
        if not raw.isdigit():
            print("Enter a number.")
            continue
        g = int(raw)
        if g == secret:
            print(f"Correct in {i} tries.")
            return 0
        print("Too low." if g < secret else "Too high.")
    print(f"Out of tries. Number was {secret}.")
    return 1

if __name__ == "__main__":
    raise SystemExit(main())
