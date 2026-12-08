# --- Day 3: Foggy Forest ---

The train comes to a stop in a large, misty forest. The Elves are here for **petrichor**, and they need the highest quality petrichor possible. The best petrichor comes from natural forests, but the Elves are having trouble remembering whether this part of the forest is [natural](https://en.wikipedia.org/wiki/Old-growth_forest) or [artificial](https://en.wikipedia.org/wiki/Tree_plantation).

The local [afforestation](https://en.wikipedia.org/wiki/Afforestation) protocols call for trees in artificial forests to be somewhat evenly spaced, causing them to sometimes appear in predictable arrangements. Even if the forest has been left unattended for a while, these predictable arrangements can sometimes still be detected.

That's where you come in. The Elves hand you a map of all of the trees in the area (your puzzle input).

The map is a grid where each position either contains a tree (`#`) or just ground (`.`). Your job is to count the number of times that four trees occur exactly at the four corners of a grid-aligned [square](https://en.wikipedia.org/wiki/Square).

For example, each of these small maps contains one square:
```
#...#
.....
.....
.....
#...#
```
```
.#..#
.....
.....
.#..#
.....
```
```
.....
.....
.##..
.##..
.....
```
```
#.###
.**#**#.**#**
##.##
.#.#.
.**#**#.**#**
```

These maps each contain two squares:
```
#..#
.##.
.##.
#..#
```
```
#...#
.....
..#.#
.....
#.#.#
```
```
#...#..
.......
..#...#
.......
#...#..
.......
..#...#
```
```
.##..
.##.#
.....
#.##.
..##.
```

This map contains `**5**` squares (four small and one large):
```
#.#.#
.....
#.#.#
.....
#.#.#
```

This map contains `**30**` squares:
```
#####
#####
#####
#####
#####
```

Analyze your map of all the trees in the area. **How many squares does the map contain?**
