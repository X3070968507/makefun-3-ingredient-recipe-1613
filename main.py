"""One-line 3-ingredient home recipe that tastes expensive."""

import os

LINE = (
    "Sweet potatoes, white miso, butter: bake whole at 220°C 50 minutes "
    "until collapsing, split and mash in miso-butter — caramel-salty, "
    "glossy, spoon-soft."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, len(LINE)
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
