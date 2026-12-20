"""Print a one-line excuse for forgetting a birthday."""

ENTRY = "I sent your birthday flowers to your mother. She cried, framed the card, and called you to say you'd raised a thoughtful friend. We can never tell her."


def main():
    print(ENTRY)
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(ENTRY + "\n")
    except OSError:
        pass


if __name__ == "__main__":
    main()
