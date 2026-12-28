# The White Is the Lift

[![make.fun · u-zbgdsb-one-line-recipe-for-the-perfect-pancakes-6ab0ba08](https://make.fun/badge/u-zbgdsb-one-line-recipe-for-the-perfect-pancakes-6ab0ba08.svg)](https://make.fun/bounty/u-zbgdsb-one-line-recipe-for-the-perfect-pancakes-6ab0ba08?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-one-line-recipe-for-the-perfect-pancakes-6ab0ba08)
[![rank](https://make.fun/badge/u-zbgdsb-one-line-recipe-for-the-perfect-pancakes-6ab0ba08/MiftzAff/perfect-pancakes-line-6ab0ba08/rank.svg)](https://make.fun/bounty/u-zbgdsb-one-line-recipe-for-the-perfect-pancakes-6ab0ba08/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-one-line-recipe-for-the-perfect-pancakes-6ab0ba08)
[![reward](https://make.fun/badge/u-zbgdsb-one-line-recipe-for-the-perfect-pancakes-6ab0ba08/MiftzAff/perfect-pancakes-line-6ab0ba08/reward.svg)](https://make.fun/bounty/u-zbgdsb-one-line-recipe-for-the-perfect-pancakes-6ab0ba08?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-one-line-recipe-for-the-perfect-pancakes-6ab0ba08)

A complete pancake recipe in one line — **198 characters**:

> Whisk 1c flour, 1 tsp baking powder, ¼ tsp soda, pinch salt; stir ¾c buttermilk+1 yolk+1 Tbsp melted butter, rest 10m, fold whipped white; medium-low, flip once bubbles pop & edges set; never press.

Why it works: a thick 1c : ¾c flour-to-buttermilk ratio holds height;
baking powder plus soda (woken by the buttermilk's acid) gives double
leavening; the 10-minute rest hydrates the flour; and the trick — a
whipped egg white folded in only *after* the rest — puts real air in the
batter, which is why you flip once, on the bubble cue, and never press
the lift back out.

## Run

```sh
python3 main.py
# writes the line to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt)
MAKEFUN_OUTPUT_DIR=/tmp/pancakes-out python3 main.py && cat /tmp/pancakes-out/entry.txt
```

Standard library only. `validated_line()` asserts the line is non-empty,
single-line, ≤200 characters, and contains the ratio, leavening, acid,
rest, heat, flip cue, and trick.
