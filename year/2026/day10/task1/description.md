# --- Day 10: Icy Expanse ---

The train comes to rest alongside a large frozen lake. The thick layer of ice makes the lakebed an ideal location for harvesting **time crystals**, which are absolutely critical for... actually, nobody seems to know what they're for. But you apparently need a lot of them.

The time crystals are harvested by groups of robots; to prevent interference, each group of robots is isolated from the others. Before time crystals can be safely collected from a particular group of robots, all of the robots need to be **simultaneously safe** in specially-shielded shelters.

Each robot's area is mildly labyrinthian; after hearing stories of your adventures on [Neptune](/2019/day/18), the Elves have asked if you can help **navigate the robots to safety**. They would like to minimize the amount of time that the delicate harvesting operations are disrupted.

Fortunately, the Elves already have a complete map of the region managed by each group of robots (your puzzle input). Regions are separated by blank lines; each region consists of **paths** (`.`), **crystals** (`#`), **robots** (`@`), and **shelters** (`S`). (Robots are shown in their starting position; each robot starts on a path tile.) For example:
```
###################
#**@**#...#**@**....#**@**....#
#.#.#.#.###.#.#####
#...#.#.#.#.#.#...#
#.#####.#.#.#.#.#.#
#....**S**#...#**S**#...#**S**#
###################

#########################
#**@**..#.#**@**....#**@**..#.#**@**....#
#.###.#.#####.#.#.#####.#
#.....#.#...#.#.#.#.#...#
#####.#.#.###.###.#.#.###
#....**S**#....**S**#....**S**#....**S**#
#########################

#########################
#**@**..#...#**@**....#.#**@**......#
#.#.#.#.#.#####.#.#.#####
#.#...#.#.#.....#.#.....#
#.#######.#.###.#.#####.#
#...#...#.#...#.#.#...#.#
#.#.#.###.###.#.#.###.#.#
#.#....**S**#.....#**S**#...#..**S**#
#########################
```

As many times as you need to, you can send any single robot an **instruction** to move up, down, left, or right. For each region, you need to determine the **fewest instructions** required to move all robots onto a shelter. Robots may only occupy paths or shelters; they will never move onto crystals, as doing so would disrupt them. Two robots may not simultaneously occupy the same path or shelter.

Consider the first region in the above example:
```
###################
#**@**#...#**@**....#**@**....#
#.#.#.#.###.#.#####
#...#.#.#.#.#.#...#
#.#####.#.#.#.#.#.#
#....**S**#...#**S**#...#**S**#
###################
```

This region contains three robots and three shelters. The fewest instructions required to place all three robots in separate shelters is `**28**`; one way to do this is:
    - The leftmost robot can move to a shelter in `8` instructions: `DDDDRRRR`
    - The middle robot can move to a shelter in `8` instructions: `RRRRDDDD`
    - The last robot can move to a shelter in `12` instructions: `DDDDRRUURRDD`

The second region contains four robots. The fewest instructions required to place all four robots in shelters is `**36**`.

The third region contains three robots. The fewest instructions required to place all three robots in shelters is `**48**`.

Due to issues with signal interference, the Elves need to know what you get if you **multiply together** the minimum instructions required for each region. In this example, this product is 28 * 36 * 48 = `**48384**`.

For each region, determine the minimum number of instructions required to move every robot in that region into its own shelter. **What do you get if you multiply these values together?**
