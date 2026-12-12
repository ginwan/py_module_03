import random


def ft_data_alchemist() -> None:
    player = [
            'Alice', 'bob', 'Charlie',
            'dylan', 'Emma', 'Gregory',
            'john', 'kevin', 'Liam'
            ]

    print("=== Game Data Alchemist ===\n")
    print(f"Initial list of players: {player}")

    cap_player = [x.capitalize() for x in player]
    print(f"New list with all names capitalized: {cap_player}")

    only_cap_player = [x for x in player if x == x.capitalize()]
    print(f"New list of capitalized names only: {only_cap_player}")

    scores = {name: random.randint(50, 1000) for name in only_cap_player}
    print(f"Score dict: {scores}")

    average = sum(scores.values())/len(scores)
    print(f"Score average is: {average}")

    high_score = {
                player: score
                for player, score in scores.items()
                if score > average
                }
    print(f"High scores: {high_score}")


if __name__ == "__main__":
    ft_data_alchemist()
