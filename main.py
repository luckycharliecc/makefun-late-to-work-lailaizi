"""Late to Work excuse — entry for make.fun.

One line, at most 160 characters, in log form. Clause one names
the victim, the irreplaceable loss and the first time: the 9:00
promotion handed to yesterday's shirt. Clause two is the evidence
only, no justification: at 8:40 Lailaizi, the true legible detail
no neighbour can copy — 1.75 kg Maltese — asleep on the only
clean one. The last word flips the first shirt against the second.
No calico, wink, clover, collar or shop detail.
"""
import os


def get_line():
    dog = "Lailaizi, 1.75 kg Maltese"
    return (
        "9:00: my promotion, handed to yesterday's shirt. "
        f"8:40: {dog}, asleep on my only clean one."
    )


def main():
    line = get_line()
    assert 1 <= len(line) <= 160, len(line)
    assert "\n" not in line
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
