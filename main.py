"""One last line at 1% battery, for make.fun."""
import os

LINE = "At 1%, honesty: your 2 a.m. texts were a mistake, your alarm is set for 6, and I am taking both secrets with me. Goodnight."
CAP = 159


def write_entry():
    target = "/output/entry.txt"
    try:
        os.makedirs(os.path.dirname(target), exist_ok=True)
        with open(target, "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    except OSError:
        with open("./entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")

if __name__ == "__main__":
    assert len(LINE) == 123, len(LINE)
    assert len(LINE) <= CAP, len(LINE)
    write_entry()
    print(LINE)
