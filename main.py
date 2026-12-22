# SPDX-License-Identifier: MIT
import os

# Golden Pillow Mist: pillow class. One 50g spray bottle:
# 40g water + 7.5g alcohol + 2.5g fragrance (5%, 50 drops).
RECIPE = (
    "Golden Pillow Mist, a J'adore-inspired pillow mist for one "
    "small 50g spray bottle: pour 40g distilled water and 7.5g "
    "perfumer's alcohol into the bottle, then count in 2.5g "
    "fragrance oils (5%, 50 drops) base first: musk 5, vanilla 5, "
    "cedar 3, blackberry 3; then heart: jasmine 5, "
    "lily-of-the-valley 3, tuberose 3, freesia 3, rose 5, orchid "
    "3, plum 3, violet 3; then top last: pear 5, melon 3, magnolia "
    "3, peach 3, mandarin 3, bergamot 3. Cap and shake 1 minute. "
    "Rest cool and dark 14 days, shaking daily; sniff-test day 7 "
    "on a tissue, jasmine should bloom first. Mist your pillow "
    "twice before bed, dab wrists too: pear sparkles, jasmine-rose "
    "blooms, musk-vanilla-cedar trails 6-8 hours through sleep. "
    "Patch test a spray on your inner forearm, wait 24 hours, skip "
    "broken skin, wash off if it itches or reddens."
)


def main():
    # Gate: UTF-8 text of 1 to 900 characters, not only white space.
    assert 1 <= len(RECIPE) <= 900
    assert RECIPE.strip() == RECIPE
    for note in ("pear", "melon", "magnolia", "peach", "mandarin",
                 "bergamot", "jasmine", "lily-of-the-valley", "tuberose",
                 "freesia", "rose", "orchid", "plum", "violet", "musk",
                 "vanilla", "cedar", "blackberry"):
        assert note in RECIPE, note
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(RECIPE + "\n")


if __name__ == "__main__":
    main()
