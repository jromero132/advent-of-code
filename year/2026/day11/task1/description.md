# --- Day 11: Sprawling Warehouse ---

The Elves bring the train to a stop at a massive storage facility that seems to go on forever. Due to its proximity to the North Pole complex, a vast array of useful things have been staged here. Today, the Elves just need to grab the official North Pole hard copy of **pi**.

You all make your way inside and find the on-duty warehouse manager. He explains[^1] that the bad weather recently caused a nearby tree to fall and take out the power lines for the facility. Although they managed to repair the power lines, the brief power outage had given one of the Elves an opportunity to take a walk, during which she found a particularly cool rock. When she brought the rock back, another Elf got a little too excited about it, startling yet another Elf across the warehouse, who spilled his coffee on the only computer old enough to run the warehouse logistics software that tracks where items are located.

They do have a backup copy of the warehouse logistics software (your puzzle input), but no computer to run it on. Fortunately, he **does** remember that the **official North Pole hard copy of pi** is item number **`2026`**. You should be able to feed that item number into the software to get the location of pi.

The logistics software runs on a computer that has only a single [register](https://en.wikipedia.org/wiki/Hardware_register) called the **accumulator**, or `acc` for short. The software is written in a simple but unusual assembly language which only has two instructions:
    - `acc = acc + X` takes the current value of the accumulator, adds `X` to it, and stores the result back into the accumulator.
    - `acc = X - acc` takes the value `X`, subtracts the value of the accumulator from it, and stores the result into the accumulator.

So, if the accumulator contains `11`, the instruction `acc = acc + -3` would change the accumulator to `8`. After that, the instruction `acc = 93 - acc` would change the accumulator to `85`.

Optionally, any instruction can be modified by a single conditional expression which appears after the instruction. This condition can be in one of two forms:
    - `... if acc < Y` means the instruction is only run if the accumulator's value is less than `Y`.
    - `... if acc > Y` means the instruction is only run if the accumulator's value is greater than `Y`.

So, if the accumulator starts with the value `90`, running the instruction `acc = acc + 10 if acc < 100` would change the accumulator to `100`. If the same instruction were run a second time, it would do nothing, leaving `100` in the accumulator.

For example, suppose you had the following logistics software:
```
acc = acc + 48 if acc < 460
acc = 1538 - acc
acc = 2109 - acc if acc > 1055
acc = acc + 513
acc = acc + -8 if acc > 1554
acc = 3937 - acc
acc = 4773 - acc if acc > 2385
acc = acc + 1 if acc > 2380
acc = 4765 - acc if acc < 2382
acc = acc + -1 if acc < 2384
acc = 4769 - acc if acc < 2385
acc = acc + -359
```

To run the program, initialize the accumulator to the item number of the item you would like to locate, `2026`. Then, execute each instruction from top to bottom. Afterward, the accumulator will contain the ID of the location where that item is stored.

In the above example, running the logistics software on item number `2026` produces a location ID of `**3545**`.

**What location ID does the logistics software report for item number `2026`?**

[^1]: [explains] There were actually like 17 other things that happened before the cool rock part, but he skipped over explaining most of them in the interest of time.
