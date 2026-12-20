"""One line from a houseplant that has given up.

The joke is not thirst by itself. It is months of weekly care lavished
on a plastic fern while the living plant is treated as dramatic for
showing the neglect. The last clause is the surrender: it has stopped
asking.
"""

import os
import shutil


LINE = (
    "Since August you've watered the plastic fern every Sunday and "
    "called me dramatic for dropping leaves, so I've stopped asking."
)


def clear_children(directory):
    """Remove the contents of directory without removing directory itself.

    The grader may mount the output directory, so deleting the directory
    itself can fail even though clearing its children is safe.
    """
    for name in os.listdir(directory):
        path = os.path.join(directory, name)
        if os.path.isdir(path) and not os.path.islink(path):
            shutil.rmtree(path)
        else:
            os.remove(path)


def main():
    if not 1 <= len(LINE) <= 160:
        raise ValueError("entry must be between 1 and 160 characters")
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("entry must be one line")

    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    clear_children(output_dir)

    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="\n") as entry:
        entry.write(LINE + "\n")


if __name__ == "__main__":
    main()
