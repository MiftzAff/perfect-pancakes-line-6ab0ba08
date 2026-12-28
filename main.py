"""One-line pancake recipe: the white is the lift.

Design notes (push entry, replacing the 'lumps' angle):
- Ratio first: 1c flour to 3/4c buttermilk keeps the batter thick enough
  to hold height instead of spreading thin.
- Double leavening with acid: 1 tsp baking powder for steady rise plus
  1/4 tsp soda, which the buttermilk's acid activates for extra bubbles
  and browning.
- Rest before the trick: 10 minutes hydrates the flour and relaxes
  gluten; the whipped egg white is folded in only AFTER the rest so its
  air survives to the pan. That white, not stirring, is the memorable
  trick -- and pressing the pancake would squeeze that air back out.
- Cook cue, not a timer: medium-low heat, flip once when bubbles pop
  and the edges set; a second flip or a spatula press deflates it.
"""

import os
from pathlib import Path

MAX_CHARS = 200
TITLE = "The White Is the Lift"

LINE = (
    "Whisk 1c flour, 1 tsp baking powder, \u00bc tsp soda, pinch salt; "
    "stir \u00bec buttermilk+1 yolk+1 Tbsp melted butter, rest 10m, "
    "fold whipped white; medium-low, flip once bubbles pop & edges set; "
    "never press."
)


def validated_line() -> str:
    """Return LINE after asserting every contest beat is present."""
    line = LINE.strip()
    assert line, "line must be non-empty"
    assert "\n" not in line and "\r" not in line, "line must be one line"
    assert len(line) <= MAX_CHARS, f"line is {len(line)} chars, max {MAX_CHARS}"
    beats = {
        "flour-to-liquid ratio": ("1c flour", "\u00bec buttermilk"),
        "leavening": ("baking powder", "soda"),
        "acid": ("buttermilk",),
        "resting time": ("rest 10m",),
        "pan heat": ("medium-low",),
        "flip cue": ("bubbles pop", "edges set", "flip once"),
        "memorable trick": ("fold whipped white", "never press"),
    }
    for name, needles in beats.items():
        for needle in needles:
            assert needle in line, f"missing {name}: {needle!r}"
    return line


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(validated_line() + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
