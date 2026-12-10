import sys


def ft_score_analytics() -> None:
    scores = []

    print("=== Player Score Analytics ===")

    if len(sys.argv) > 1:
        for i in range(1, len(sys.argv)):
            try:
                valid_score = int(sys.argv[i])
                scores.append(valid_score)
            except ValueError:
                print(f"Invalid parameter: '{sys.argv[i]}'")

    if scores:
        print(f"Scores processed: {scores}")
        print(f"Total players: {len(scores)}")
        print(f"Total score: {sum(scores)}")
        print(f"Average score: {sum(scores)/(len(scores))}")
        print(f"High score:: {max(scores)}")
        print(f"Low score:: {min(scores)}")
        print(f"Score rang: {max(scores) - min(scores)}")
    else:
        print(
            "No scores provided. Usage: "
            "python3 ft_score_analytics.py <score1> <score2> ..."
            )


if __name__ == "__main__":
    ft_score_analytics()
