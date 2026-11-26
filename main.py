"""One-line entry: Rename the Planet."""

LINE = "Mars is now 'Dustbucket' — because it spent four billion years cosplaying as a beach with no ocean."

MAX_CHARS = 200


def main() -> None:
    if len(LINE) > MAX_CHARS:
        raise SystemExit(f"line is {len(LINE)} chars, cap is {MAX_CHARS}")
    print(LINE)


if __name__ == "__main__":
    main()
