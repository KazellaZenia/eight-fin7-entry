"""Noodle Lasso Catches the Shrimp and Egg.

Writes the square ramen-kitchen picture to the harness output path.
The octopus chef swings a long noodle like a lasso and catches the
shrimp and egg mid-air over the steaming pot.
"""

import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
PICTURE = os.path.join(HERE, "picture.jpg")


def output_path():
    # The harness sets MAKEFUN_OUTPUT_DIR; /output is the kit default.
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(folder, "entry.png")


def main():
    target = output_path()
    parent = os.path.dirname(target)
    if parent:
        os.makedirs(parent, exist_ok=True)
    shutil.copyfile(PICTURE, target)
    return target


if __name__ == "__main__":
    main()
