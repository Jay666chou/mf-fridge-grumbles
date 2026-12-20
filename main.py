import os

TEXT = """At 2 a.m. you whisper 'what am I doing with my life?' to a jar of pickles. I checked. The pickles don't know either."""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
