"""Write the funniest believable excuse for forgetting an important meeting."""

LINE = "Sorry, I was so prepared for the meeting that I rehearsed it alone, applauded myself, and left."


def main():
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
