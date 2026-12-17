import sys


def ft_score_analytics(score: list[int]) -> None:
    try:
        average = sum(score) / len(score)
        print("\n=== Player Score Analytics ===\n")
        print(f"Scores processed: {score}")
        print(f"Total players: {len(score)}")
        print(f"Total score: {sum(score)}")
        print(f"Average score: {average}")
        print(f"High score: {max(score)}")
        print(f"Low score: {min(score)}")
        print(f"Score range: {max(score) - min(score)}")
    except (ValueError, TypeError, ZeroDivisionError):
        print("No scores provided.")


def main() -> None:
    scores: list[int] = []
    
    for item in sys.argv[1:]:
        try:
            scores += [int(item)]
        except ValueError:
            print(f"Invalid parameter: '{item}'")
    ft_score_analytics(scores)


if __name__ == "__main__":
    main()
