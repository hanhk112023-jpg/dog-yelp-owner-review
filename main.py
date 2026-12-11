"""A dog reviews living with its owner, Yelp-style, in one line.

The joke is built from one household seen at floor level: the owner is
the chef, the chicken tax is the complaint, the chewed slipper left out
as decor is the detail only this dog would know, and the reserved couch
cushion is why the review still lands at four stars. The rating comes
first so the verdict reads before the cap, and the line stays inside
the 199-character limit with room to spare.
"""

import os

REVIEW = (
    "★★★★☆ Returning weekly: chef microwaves my chicken, steals half "
    "'for quality control', leaves one slipper as table decor — yet my "
    "couch cushion by his feet is reserved nightly, no booking needed."
)


def main():
    line = " ".join(REVIEW.split())
    assert 1 <= len(line) <= 199, len(line)
    assert "\n" not in line
    print(line)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(line + "\n")
        os.chmod("/output/entry.txt", 0o644)
    except OSError:
        pass


if __name__ == "__main__":
    main()
