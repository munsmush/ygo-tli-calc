import random
import os
import subprocess

def setLP():
    while True:
        decision = input("Default Life Points? Y or n: ").strip().lower()
        if decision in ("y", "n"):
            break
        print("Enter Y or n")

    if decision == "y":
        return 8000, 8000
    else:
        while True:
            try:
                cusLP = int(input("Enter Custom Life Points: "))
            except ValueError:
                print("Enter a whole number")
                continue
            if cusLP < 1:
                print("Use a value greater than 0")
                continue
            else:
                return cusLP, cusLP

def coinFlip():
    return random.choice(["Heads", "Tails"])

def dieRoll():
    return random.randint(1, 6)

def subtractLP(player1, player2):
    while True:
        try:
            choice = int(input("Select player: "))
        except ValueError:
            print("Enter a whole number")
            continue
        if choice < 1 or choice > 2:
            print("Select either Player 1 or Player 2")
            continue
        break

    while True:
        try:
            subLP = int(input("Enter a value to subtract: "))
        except ValueError:
            print("Enter a whole number: ")
            continue
        if subLP < 1:
            print("Use a value greater than 0")
            continue
        break

    if choice == 1:
        return (player1 - subLP), player2
    else:
        return player1, (player2 - subLP)

def clear():
    command = ["cmd", "/c", "cls"] if os.name == "nt" else ["clear"]
    subprocess.run(command, check=False)

def addLP(player1, player2):
    while True:
        try:
            choice = int(input("Select player: "))
        except ValueError:
            print("Enter a whole number")
            continue
        if choice < 1 or choice > 2:
            print("Select either Player 1 or Player 2")
            continue
        break

    while True:
        try:
            subLP = int(input("Enter a value to subtract: "))
        except ValueError:
            print("Enter a whole number: ")
            continue
        if subLP < 1:
            print("Use a value greater than 0")
            continue
        break

    if choice == 1:
        return (player1 + subLP), player2
    else:
        return player1, (player2 + subLP)

def declareWin(player1, player2):
    if player1 <= 0:
        print("Player 1 Wins!")
    elif player2 <= 0:
        print("Player 2 Wins!")

################################

player1, player2 = setLP()
refresh = True

while True:
    if refresh == True:
        print("Player 1: ", player1)
        print("Player 2: ", player2)

        print("1. Subtract Life Points")
        print("2. Add Life Points")
        print("3. Flip Coin")
        print("4. Roll Die")
        print("5. Exit")

    refresh = True

    try:
        choice = int(input("Choose an option: "))
    except ValueError:
        print("Enter a whole number")
        continue

    if choice < 1 or choice > 5:
        print("Not an option")
        continue

    if choice == 1:
        player1, player2 = subtractLP(player1, player2)
        clear()
    elif choice == 2:
        player1, player2 = addLP(player1, player2)
        clear()
    elif choice == 3:
        print(coinFlip())
        refresh = False
    elif choice == 4:
        print(dieRoll())
        refresh = False
    elif choice == 5:
        clear()
        break
