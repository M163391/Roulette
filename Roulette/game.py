import random
import time

def play_game():
    print("=== Roulette Game ===")

    # setup players
    num_players = int(input("How many players? "))
    players = []

    for i in range(num_players):
        name = input(f"Enter name for Player {i+1}: ")
        players.append(name)

    # setup numbers
    number_range = int(input("Max number (e.g. 6)? "))
    losing_count = int(input("How many losing numbers? "))

    numbers = list(range(1, number_range + 1))

    # generate losing numbers once
    losing_numbers = random.sample(numbers, losing_count)

    active_players = players.copy()
    turn = 0

    print("\nGame starting...\n")

    while len(active_players) > 1:

        player = active_players[turn % len(active_players)]

        try:
            choice = int(input(f"{player}, pick a number (1-{number_range}): "))
        except:
            print("Invalid input. Try again.\n")
            continue

        if choice < 1 or choice > number_range:
            print("Number out of range.\n")
            continue

        if choice not in numbers:
            print("That number was already picked.\n")
            continue

        print("Checking...")
        time.sleep(1)

        if choice in losing_numbers:
            print(f"{player} picked {choice} and is OUT!\n")
            active_players.remove(player)
        else:
            print(f"{player} is safe!\n")

        numbers.remove(choice)

        print("Players left:", ", ".join(active_players))
        print()

        turn += 1

    print(f"🎉 {active_players[0]} wins!")


if __name__ == "__main__":
    play_game()