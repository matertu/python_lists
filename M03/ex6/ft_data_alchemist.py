import random


def main() -> None:
    print("=== Game Data Alchemist ===")
    print()
    players: list[str] = [
        "Alice",
        "bob",
        "Charlie",
        "dylan",
        "Emma",
        "Gregory",
        "john",
        "kevin",
        "Liam",
    ]
    all_cap: list[str] = [name.capitalize() for name in players]
    only_cap: list[str] = [n for n in players if n == n.capitalize()]

    print(f"Initial list of players: {players}")
    print(f"New list with all names capitalized: {all_cap}")
    print(f"New list of capitalized names only: {only_cap}")
    print()

    scores: dict[str, int] = {n: random.randint(1, 1000) for n in all_cap}
    avg: float = sum(scores.values()) / len(scores)
    high_scores: dict[str, int] = {k: v for k, v in scores.items() if v > avg}

    print(f"Score dict: {scores}")
    print(f"Score average is {round(avg, 2)}")
    print(f"High scores: {high_scores}")


if __name__ == "__main__":
    main()
