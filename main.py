import os

# Final prediction, revised for the judge brief: eerie plausibility from
# timestamped appliance evidence, wit in losing a domestic argument
# officially and in writing, and a quotable closing beat.
LINE = (
    "In 2030, couples won't argue about loading the dishwasher wrong; "
    "its app will present timestamped evidence, and one of you will "
    "lose officially, in writing."
)


def main():
    assert 1 <= len(LINE) <= 180
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
