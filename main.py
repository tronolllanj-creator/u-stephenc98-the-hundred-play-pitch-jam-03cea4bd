# A simple generator that outputs the game pitch for Echo Draft, an architectural exploration game.
import os

PITCH = """Name: Echo Draft
Hook: Translate bat echolocation into architectural blueprints before dawn.
Core loop: Ping pitch-black ruins, watch soundwaves outline hidden pillars, trace glowing wireframes onto paper, and balance stamina against fading night.
Why replay: Shifting room layouts and sound-absorbing moss change each run; daily cathedral contracts pull you back tomorrow."""


def main():
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    file_path = os.path.join(output_dir, "entry.txt")
# The file must contain only the pitch plus a trailing newline because the gate allows 1-800 characters.
    with open(file_path, "w", encoding="utf-8") as f:
        f.write(PITCH + "\n")


if __name__ == "__main__":
    main()
