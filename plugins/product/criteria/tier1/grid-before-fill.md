---
id: grid-before-fill
tier: 1
applies: "a layout with columns or cards side by side, and any change to a frame or style that several screens share"
severity: warning
source: "author's decision, 2026-09"
---

## Rule

Empty space is not removed by breaking the outer alignment of columns; a shared frame is re-measured on every screen that uses it

## Look at

- The top and bottom edges of the outermost cards in each column. Each set of edges should be one number.
- A card whose height was changed to fit its content: does its column still end where the others do?
- A shared frame, component or style in the change: list every screen that uses it, and measure the same edges on each, in each of its states.
- Judge by coordinates, not by eye.

## Why

A half-empty card looks like waste, so its height is cut to fit what is in it, and its column now stops well short of the one beside it. On a settings screen with two columns of cards, that ragged edge is more noticeable than the empty space was. The same repair made on a layout frame that other screens share fixes the screen being looked at and breaks the ones nobody opened.
