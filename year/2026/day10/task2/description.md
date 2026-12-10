# --- Part Two ---

Unfortunately, transmitting the instruction sequences you've proposed would generate too much interference and risk destabilizing the time crystals.

There is an alternative that could reduce the amount of transmitted data, but it's experimental and harder to use: **broadcast mode**.

In broadcast mode, you can no longer send instructions to a single robot. Instead, you can only send an instruction to **all robots in a group**. So, if you send a group an instruction to move right, **every robot** in the group will move right if it is able to do so (and will otherwise do nothing).

For each group, you need to find the minimum number of instructions required so that **every robot is in a shelter** at the same time. Robots don't all need to **enter** the shelter at the same time; robots can wait in shelters while other robots in the group finish their journey. However, robots **still follow instructions** while in a shelter; if a robot is in a shelter but receives an instruction it can follow, **it will leave the shelter[^1]**, and will need to be instructed to return to it.

Using broadcast mode, the group of robots in the first region of the above example can be moved into shelters after only `**21**` instructions. One way to achieve this is via `RRRRDLLLLDDDDRRUURRDD`:
```
Initial state:
###################
#**@**#...#**@**....#**@**....#
#.#.#.#.###.#.#####
#...#.#.#.#.#.#...#
#.#####.#.#.#.#.#.#
#....**S**#...#**S**#...#**S**#
###################

After instruction 1 (right):
###################
#**@**#...#.**@**...#.**@**...#
#.#.#.#.###.#.#####
#...#.#.#.#.#.#...#
#.#####.#.#.#.#.#.#
#....**S**#...#**S**#...#**S**#
###################

After instruction 2 (right):
###################
#**@**#...#..**@**..#..**@**..#
#.#.#.#.###.#.#####
#...#.#.#.#.#.#...#
#.#####.#.#.#.#.#.#
#....**S**#...#**S**#...#**S**#
###################

After instruction 3 (right):
###################
#**@**#...#...**@**.#...**@**.#
#.#.#.#.###.#.#####
#...#.#.#.#.#.#...#
#.#####.#.#.#.#.#.#
#....**S**#...#**S**#...#**S**#
###################

After instruction 4 (right):
###################
#**@**#...#....**@**#....**@**#
#.#.#.#.###.#.#####
#...#.#.#.#.#.#...#
#.#####.#.#.#.#.#.#
#....**S**#...#**S**#...#**S**#
###################

After instruction 5 (down):
###################
#.#...#.....#....**@**#
#**@**#.#.#.###**@**#.#####
#...#.#.#.#.#.#...#
#.#####.#.#.#.#.#.#
#....**S**#...#**S**#...#**S**#
###################

After instruction 6 (left):
###################
#.#...#.....#...**@**.#
#**@**#.#.#.###**@**#.#####
#...#.#.#.#.#.#...#
#.#####.#.#.#.#.#.#
#....**S**#...#**S**#...#**S**#
###################

After instruction 7 (left):
###################
#.#...#.....#..**@**..#
#**@**#.#.#.###**@**#.#####
#...#.#.#.#.#.#...#
#.#####.#.#.#.#.#.#
#....**S**#...#**S**#...#**S**#
###################

After instruction 8 (left):
###################
#.#...#.....#.**@**...#
#**@**#.#.#.###**@**#.#####
#...#.#.#.#.#.#...#
#.#####.#.#.#.#.#.#
#....**S**#...#**S**#...#**S**#
###################

After instruction 9 (left):
###################
#.#...#.....#**@**....#
#**@**#.#.#.###**@**#.#####
#...#.#.#.#.#.#...#
#.#####.#.#.#.#.#.#
#....**S**#...#**S**#...#**S**#
###################

After instruction 10 (down):
###################
#.#...#.....#.....#
#.#.#.#.###.#**@**#####
#**@**..#.#.#.#**@**#.#...#
#.#####.#.#.#.#.#.#
#....**S**#...#**S**#...#**S**#
###################

After instruction 11 (down):
###################
#.#...#.....#.....#
#.#.#.#.###.#.#####
#...#.#.#.#.#**@**#...#
#**@**#####.#.#**@**#.#.#.#
#....**S**#...#**S**#...#**S**#
###################

After instruction 12 (down):
###################
#.#...#.....#.....#
#.#.#.#.###.#.#####
#...#.#.#.#.#.#...#
#.#####.#.#.#**@**#.#.#
#**@**...**S**#...#**@**#...#**S**#
###################

After instruction 13 (down):
###################
#.#...#.....#.....#
#.#.#.#.###.#.#####
#...#.#.#.#.#.#...#
#.#####.#.#.#.#.#.#
#**@**...**S**#...#**@**#**@**..#**S**#
###################

After instruction 14 (right):
###################
#.#...#.....#.....#
#.#.#.#.###.#.#####
#...#.#.#.#.#.#...#
#.#####.#.#.#.#.#.#
#.**@**..**S**#...#**@**#.**@**.#**S**#
###################

After instruction 15 (right):
###################
#.#...#.....#.....#
#.#.#.#.###.#.#####
#...#.#.#.#.#.#...#
#.#####.#.#.#.#.#.#
#..**@**.**S**#...#**@**#..**@**#**S**#
###################

After instruction 16 (up):
###################
#.#...#.....#.....#
#.#.#.#.###.#.#####
#...#.#.#.#.#.#...#
#.#####.#.#**@**#.#**@**#.#
#..**@**.**S**#...#**S**#...#**S**#
###################

After instruction 17 (up):
###################
#.#...#.....#.....#
#.#.#.#.###.#.#####
#...#.#.#.#**@**#.#**@**..#
#.#####.#.#.#.#.#.#
#..**@**.**S**#...#**S**#...#**S**#
###################

After instruction 18 (right):
###################
#.#...#.....#.....#
#.#.#.#.###.#.#####
#...#.#.#.#**@**#.#.**@**.#
#.#####.#.#.#.#.#.#
#...**@****S**#...#**S**#...#**S**#
###################

After instruction 19 (right):
###################
#.#...#.....#.....#
#.#.#.#.###.#.#####
#...#.#.#.#**@**#.#..**@**#
#.#####.#.#.#.#.#.#
#....**@**#...#**S**#...#**S**#
###################

After instruction 20 (down):
###################
#.#...#.....#.....#
#.#.#.#.###.#.#####
#...#.#.#.#.#.#...#
#.#####.#.#**@**#.#.#**@**#
#....**@**#...#**S**#...#**S**#
###################

After instruction 21 (down):
###################
#.#...#.....#.....#
#.#.#.#.###.#.#####
#...#.#.#.#.#.#...#
#.#####.#.#.#.#.#.#
#....**@**#...#**@**#...#**@**#
###################
```

In the second region of the example, the fewest instructions required to place all four robots in shelters is `**16**`; one way to do this is by broadcasting the instruction sequence `DDRRRRDDLLDRDRRR`.

In the third region of the example, the fewest instructions required to place all three robots in shelters is `**34**`; one way to do this is by broadcasting the instruction sequence `RRRLDLLDDDDRRDDRRRRUULLLUURRRRDDDD`.

Using broadcast mode, for each region, determine the minimum number of instructions required to move every robot in that region into its own shelter. **What do you get if you multiply these values together?**

[^1]: [it will leave the shelter] NO WAIT COME BACK
