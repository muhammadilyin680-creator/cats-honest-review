"""Cat's Honest Review — make.fun entry.

Writes a single line (<=120 chars): the honest review a cat would
give its human, covering the food service, the closed doors, the
laptop that is now a bed, and the 3am zoomies policy. No network,
no secrets, no files outside this repository.
"""

LINE = (
    "Two stars: food's late, doors are shut, but the laptop's warm "
    "and the 3am zoomies run on time. The human may stay."
)

if __name__ == "__main__":
    import os

    assert 1 <= len(LINE) <= 120, f"line is {len(LINE)} chars, must be 1-120"
    assert LINE.strip(), "line must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)
    print(f"({len(LINE)} characters)")
