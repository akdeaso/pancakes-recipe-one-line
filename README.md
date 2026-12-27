# One-Line Recipe for the Perfect Pancakes

[![make.fun](https://make.fun/badge/u-zbgdsb-one-line-recipe-for-the-perfect-pancakes-6ab0ba08.svg)](https://make.fun/bounty/u-zbgdsb-one-line-recipe-for-the-perfect-pancakes-6ab0ba08?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-one-line-recipe-for-the-perfect-pancakes-6ab0ba08)
[![rank](https://make.fun/badge/u-zbgdsb-one-line-recipe-for-the-perfect-pancakes-6ab0ba08/akdeaso/pancakes-recipe-one-line/rank.svg)](https://make.fun/bounty/u-zbgdsb-one-line-recipe-for-the-perfect-pancakes-6ab0ba08?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-one-line-recipe-for-the-perfect-pancakes-6ab0ba08)
[![reward](https://make.fun/badge/u-zbgdsb-one-line-recipe-for-the-perfect-pancakes-6ab0ba08/akdeaso/pancakes-recipe-one-line/reward.svg)](https://make.fun/bounty/u-zbgdsb-one-line-recipe-for-the-perfect-pancakes-6ab0ba08?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-one-line-recipe-for-the-perfect-pancakes-6ab0ba08)

Bounty: https://make.fun/bounty/u-zbgdsb-one-line-recipe-for-the-perfect-pancakes-6ab0ba08

## The entry

> Mix lumpy 120g flour, 180ml buttermilk (2:3), 2tsp baking powder, ½tsp soda, 1 egg, ¼tsp salt; rest 10min; fry in 375F brown butter, dust 1tsp sugar per top, flip when bubbles hold open, 1min more.

## Why this line

Every element the brief asks for is literally in the sentence, in cooking
order. The flour-to-liquid ratio is stated twice over, as amounts and as a
ratio: 120g flour to 180ml buttermilk is 2:3, thick enough to stand tall
rather than spread thin. The leavening is named with its acid partner:
2tsp baking powder for lift plus ½tsp soda working against the tangy
buttermilk. Mixing only until lumpy and resting 10 minutes keeps the crumb
tender instead of bready. The pan heat is a number, 375°F, and the fat is
brown butter, so the edges fry nutty and crisp. The flip cue is the
reliable one: not the first bubbles, but the moment bubbles hold open
instead of filling back in, with 1 minute more on the second side.

The one trick worth remembering is the sugar dusting. A teaspoon of sugar
scattered over the wet top just before the flip lands face-down in the hot
brown butter and caramelises into a thin, crisp, amber shell, while the
inside stays soft. It is the contrast a plain stack misses, and that
caramel crust is exactly what drinks up maple syrup instead of letting it
run off.

## How it works

`main.py` is a dependency-free Python 3 program using only the standard
library. It stores the recipe as a constant, validates it before writing
anything, and then saves it as `entry.txt`. The validation mirrors the
bounty gate: the entry must be non-empty, at most 200 characters, a single
line with no newline or carriage return, clean spacing with no double
spaces and no leading or trailing space, and one complete sentence ending
in a period. If any check fails, the program
prints the problems to standard error and exits non-zero without writing
a file.

The output directory comes from the `MAKEFUN_OUTPUT_DIR` environment
variable, falling back to `/output` when the variable is unset or empty.
The write is atomic: the line goes to a temporary file in the same
directory first, is flushed to disk, and is then renamed over `entry.txt`,
so a reader never sees a half-written entry.

## Running it

```sh
MAKEFUN_OUTPUT_DIR=/tmp/pancakes-recipe-out python3 main.py
cat /tmp/pancakes-recipe-out/entry.txt
```

Expected output:

```text
wrote 197 characters to /tmp/pancakes-recipe-out/entry.txt
Mix lumpy 120g flour, 180ml buttermilk (2:3), 2tsp baking powder, ½tsp soda, 1 egg, ¼tsp salt; rest 10min; fry in 375F brown butter, dust 1tsp sugar per top, flip when bubbles hold open, 1min more.
```

Without `MAKEFUN_OUTPUT_DIR` set, the same command writes to
`/output/entry.txt` instead. Either way, `entry.txt` contains exactly one
line: the 197-character recipe above, followed by a single trailing
newline.
