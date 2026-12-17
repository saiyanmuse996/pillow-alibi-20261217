"""Courtroom sketch, night session: the defendant is soft, rectangular, and clearly innocent."""
import os

TESTIMONY = "Your Honor, I only offered the cool side - he flipped me eleven times, sighed, and legally became part of the bedding."


def swear_in() -> int:
    assert len(TESTIMONY) <= 160, len(TESTIMONY)
    folder = "/output"
    try:
        os.makedirs(folder, exist_ok=True)
    except OSError:
        folder = "output"
        os.makedirs(folder, exist_ok=True)
    with open(f"{folder}/entry.txt", "w", encoding="utf-8") as transcript:
        transcript.write(TESTIMONY + "\n")
    return len(TESTIMONY)


if __name__ == "__main__":
    print(swear_in(), TESTIMONY)
