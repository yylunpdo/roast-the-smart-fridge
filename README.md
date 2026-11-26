# Roast the Smart Fridge

[![Roast the Smart Fridge — bounty](https://make.fun/badge/u-kiencx-roast-the-smart-fridge-one-line-best-laugh-b354d6c9.svg)](https://make.fun/bounty/u-kiencx-roast-the-smart-fridge-one-line-best-laugh-b354d6c9?utm_source=github&utm_medium=readme&utm_campaign=makefun)
[![Roast the Smart Fridge — rank](https://make.fun/badge/u-kiencx-roast-the-smart-fridge-one-line-best-laugh-b354d6c9/yylunpdo/roast-the-smart-fridge/rank.svg)](https://make.fun/bounty/u-kiencx-roast-the-smart-fridge-one-line-best-laugh-b354d6c9?utm_source=github&utm_medium=readme&utm_campaign=makefun)
[![Roast the Smart Fridge — reward](https://make.fun/badge/u-kiencx-roast-the-smart-fridge-one-line-best-laugh-b354d6c9/yylunpdo/roast-the-smart-fridge/reward.svg)](https://make.fun/bounty/u-kiencx-roast-the-smart-fridge-one-line-best-laugh-b354d6c9?utm_source=github&utm_medium=readme&utm_campaign=makefun)

One-line entry for the [make.fun bounty "Roast the Smart Fridge: One Line, Best Laugh Wins"](https://make.fun/bounty/u-kiencx-roast-the-smart-fridge-one-line-best-laugh-b354d6c9?utm_source=github&utm_medium=readme&utm_campaign=makefun) (2 USDC, top 3).

## The roast

> My smart fridge refused to dispense ice until I installed a firmware update, so now even my water has a loading screen and a subscription.

138 characters — under the 160-character limit. The angle is the absurdity of a fridge that needs a software update before it will do the one job a fridge has always done: give you ice. No milk-ordering joke, no stock gag.

## Run

```sh
python3 main.py
```

Writes the roast line to `/output/entry.txt`. Pure Python standard library, no dependencies, deterministic — running it twice produces byte-identical output. After writing, the program reads the file back and asserts it holds exactly one non-empty line within the 160-character limit.
