import random


def gen_player_achievements(achievements: list[str]) -> set[str]:
    num = random.randint(4, 12)
    get_random_set = random.sample(achievements, num)
    achievements_set = set(get_random_set)
    return achievements_set


def ft_achievement_tracker() -> None:
    achievements = [
            "First Steps",
            "Master Explorer",
            "Boss Slayer",
            "Crafting Genius",
            "World Savior",
            "Strategist",
            "Speed Runner",
            "Survivor",
            "Treasure Hunter",
            "Unstoppable",
            "Collector Supreme",
            "Untouchable",
            "Sharp Mind",
            "Hidden Path Finder",
            "Legendary Hero"
        ]
    alice = gen_player_achievements(achievements)
    bob = gen_player_achievements(achievements)
    charlies = gen_player_achievements(achievements)
    dylan = gen_player_achievements(achievements)
    union = set.union(alice, bob, charlies, dylan)
    intersection = set.intersection(alice, bob, charlies, dylan)

    print("=== Achievement Tracker System ===\n")
    print(f"Player Alice: {alice}")
    print(f"Player Bob: {bob}")
    print(f"Player Charlies: {charlies}")
    print(f"Player Dylan: {dylan}\n")

    print("All distinct achievements: "
          f"{union}\n"
          )
    print("Common achievements: "
          f"{intersection}\n"
          )
    print("Only Alice has: "
          f"{set.difference(alice, bob, charlies, dylan)}"
          )
    print("Only Bob has: "
          f"{set.difference(bob, alice, charlies, dylan)}"
          )
    print("Only Charlies has: "
          f"{set.difference(charlies, bob, alice, dylan)}"
          )
    print("Only Dylan has: "
          f"{set.difference(dylan, charlies, bob, alice)}\n"
          )
    print("Alice is missing: "
          f"{set.difference(set(achievements), alice)}"
          )
    print("Bob is missing: "
          f"{set.difference(set(achievements), bob)}"
          )
    print("Charlies is missing: "
          f"{set.difference(set(achievements), charlies)}"
          )
    print("Dylan is missing: "
          f"{set.difference(set(achievements), dylan)}"
          )


if __name__ == "__main__":
    ft_achievement_tracker()
