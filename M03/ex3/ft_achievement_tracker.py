import random


ACHIEVEMENTS: list[str] = [
    "Crafting Genius",
    "Strategist",
    "World Savior",
    "Speed Runner",
    "Survivor",
    "Master Explorer",
    "Treasure Hunter",
    "Unstoppable",
    "First Steps",
    "Collector Supreme",
    "Untouchable",
    "Sharp Mind",
    "Boss Slayer",
    "Hidden Path Finder",
]


def gen_player_achievements() -> set[str]:
    count: int = random.randint(6, 10)
    return set(random.sample(ACHIEVEMENTS, count))


def main() -> None:
    print("=== Achievement Tracker System ===")
    print()
    alice: set[str] = gen_player_achievements()
    bob: set[str] = gen_player_achievements()
    charlie: set[str] = gen_player_achievements()
    dylan: set[str] = gen_player_achievements()

    print(f"Player Alice: {alice}")
    print(f"Player Bob: {bob}")
    print(f"Player Charlie: {charlie}")
    print(f"Player Dylan: {dylan}")

    print()
    distinct_achievements: set[str] = alice.union(bob, charlie, dylan)
    print(f"All distinct achievements: {distinct_achievements}")

    print()
    common_achievements: set[str] = alice.intersection(bob, charlie, dylan)
    print(f"Common achievements: {common_achievements}")

    print()
    print(f"Only Alice has: {alice.difference(bob, charlie, dylan)}")
    print(f"Only Bob has: {bob.difference(alice, charlie, dylan)}")
    print(f"Only Charlie has: {charlie.difference(alice, bob, dylan)}")
    print(f"Only Dylan has: {dylan.difference(alice, bob, charlie)}")

    print()
    full_set: set[str] = set(ACHIEVEMENTS)
    print(f"Alice is missing: {full_set.difference(alice)}")
    print(f"Bob is missing: {full_set.difference(bob)}")
    print(f"Charlie is missing: {full_set.difference(charlie)}")
    print(f"Dylan is missing: {full_set.difference(dylan)}")


if __name__ == "__main__":
    main()
