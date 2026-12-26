"""One-Line Recipe for the Perfect Pancakes.

Writes one line of at most 200 characters to /output/entry.txt: the
flour-to-liquid ratio, leavening plus acid, resting time, pan heat, the
bubble flip cue, and the one memorable trick.
"""

from pathlib import Path

# Revision: ratio stated outright (4:3), melted butter for tenderness, and
# the bubble cue kept as the single flip signal.
LINE = (
    "Whisk 2 cups flour to 1½ cups buttermilk (4:3), 2 tsp baking powder, "
    "½ tsp soda, 1 egg, 2 tbsp melted butter; rest 10 min, medium-low pan, "
    "flip when bubbles pop, never press — lumps are lift."
)


def main() -> None:
    assert len(LINE) <= 200, len(LINE)
    assert "\n" not in LINE
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
