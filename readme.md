# Heap Validator and Visualizer (EPR-06)

A Python program developed for the "Introduction to Programming" (EPR) course at Goethe University Frankfurt (Winter Semester 2026/27). It reads a sequence of numbers representing a balanced binary tree, classifies whether the structure is a min-heap, max-heap, both, or not a heap (including strict monotonicity), and renders the tree with directed edges using Turtle graphics.

**Date:** [4/12/2026]

## Table of contents

- [Overview](#overview)
  - [Functionality](#functionality)
  - [Screenshot](#screenshot)
- [Build process](#build-process)
  - [Built with](#built-with)
  - [What I learned](#what-i-learned)
  - [Continued development](#continued-development)

## Overview

### Functionality

- **Heap logic and visualization module (`tree_heap.py`):**
  - `heap_type(values)` validates that the input is a non-empty list of numeric values, converts elements to integers, handles single-element trees as both min- and max-heaps, and checks every parent against its left (`2*k + 1`) and right (`2*k + 2`) children.
  - Uses `match`/`case` on `(isMinHeap, isMaxHeap)` to report min-heap, max-heap, both (e.g., all equal elements), or non-heap, paired with `printisStrictMonotone(isStrictMonotone)` for monotonicity output.
  - `draw_tree(values)` renders the balanced binary tree level by level with `turtle`, tracking node center coordinates in a list, halving horizontal spacing at each depth level, handling incomplete bottom levels, and drawing directed parent-to-child connections.
  - Splits rendering into helper functions: `drawCircle(pen, x, y, radius=10)` for nodes, `drawNum(pen, value, x, y)` for centered labels, and the template-provided `draw_arrow(pen, start, end, radius, head=12)` for circle-to-circle arrows.
  - Includes test calls under `if __name__ == "__main__":` for `heap_type` alongside basic drawing checks for `drawCircle` and `drawNum`.
- **Main entry point (`heap_main.py`):**
  - `read_input()` prompts for space-separated numbers and loops until every entered token passes digit validation.
  - Prints the parsed list, evaluates its heap classification via `tree_heap.heap_type(values)`, and opens the Turtle window with `tree_heap.draw_tree(values)`.

### Screenshot

![Project screenshot](screenshots/Screenshot%202026-12-24%20155508.png)

![Project screenshot](screenshots/Screenshot%202026-12-24%20155521.png)

## Build process

### Built with

- Python 3.1x (standard library only)
- `turtle` (standard library)

### What I learned

- Mapping a balanced binary tree onto a flat Python list using standard index formulas for left children (`2*k + 1`), right children (`2*k + 2`), and parents (`(k - 1) // 2`).
- Classifying multi-condition data structure states cleanly with tuple-based `match`/`case` matching, including edge cases like single-element trees and identical values.
- Structuring level-by-level tree layout geometry in `turtle` by storing rendered node coordinates and progressively halving horizontal spacing per depth level.
- Handling incomplete bottom tree levels safely by bounding the per-level loop with `min(...)` against the total list length.

### Continued development

- Improve input validation and edge-case handling (such as negative integers, empty input, and monotonicity tracking).
- Refine tree layout scaling so deeper trees stay readable without node overlap.
- Expand test coverage across helper functions and clean up naming and style conventions.
