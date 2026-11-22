import sys


def ft_score_analytics(score: list[int]) -> None:
    try:
        average = sum(score) / len(score)
        print(f"Scores processed: {score}\n")
        print(f"Total players: {len(score)}")
        print(f"Total score: {sum(score)}")
        print(f"Average score: {average}")
        print(f"High score: {max(score)}")
        print(f"Low score: {min(score)}")
        print(f"Score range: {max(score) - min(score)}")
    except (ValueError, TypeError, ZeroDivisionError):
        print(
            "\nNo scores provided. Usage: "
            "python3 ft_score_analytics.py <score1> <score2> ..."
        )


def main() -> None:
    print("=== Player Score Analytics ===")
    scores: list[int] = []
    for item in sys.argv[1:]:
        try:
            scores += [int(item)]
        except ValueError:
            print(f"Invalid parameter: '{item}'")
    print()
    ft_score_analytics(scores)


if __name__ == "__main__":
    main()
