# --- Day 6: Obscured Airfield ---

Visibility from the storms is so bad that you don't even notice the towering [control tower](https://en.wikipedia.org/wiki/Air_traffic_control#Airport_traffic_control_tower) until you're almost right next to it. Although there haven't been any planes in or out recently, an entire delivery of **pixie dust** is still here from one of the last planes that made it in. Since it's not a very safe substance to handle, the Elves shoo you away while they transfer it to the train.

Because no planes are flying, the airfield staff are taking this opportunity to install a completely new airfield lighting system. The lighting system is a **large, square grid of lights**; each light is connected to the orthogonally (not diagonally[^1]) adjacent lights by **wires**.

There's just one problem: the lighting system is currently **all tangled up**, and the Elves are having trouble untangling it. Fortunately, it comes with an **instruction manual** (your puzzle input) which describes **which lights are connected** to which other lights.

For example, suppose you had the following instruction manual:
```
7-8
6-9,8
1-4,6
5-7,6,2
9-2,4
3-1
8-3
```

Each line of text contains the ID of a light, a dash, and then a comma-separated list of other light IDs that the first light is connected to. So, the line `7-8` means "light `7` is connected to light `8`", while the line `5-7,6,2` means "light `5` is connected to light `7`, light `6`, and light `2`" (but says nothing about whether lights `7`, `6`, or `2` are connected with each other). Connections aren't directional; `1-2` means the same thing as `2-1`.

Visually, the above example unfolds into the following shape:
```
4--9--2
|  |  |
1--**6**--5
|  |  |
3--8--7
```

To begin, the Elves would like to know the ID of the light which is **exactly in the middle of the grid**. In the above example, the ID of the light in the middle of the grid is `**6**`.

Analyze the wire connections described in the instruction manual. **What is the ID of the light which is exactly in the middle of the grid?**

[^1]: [not diagonally] Yep, still dishonorable.
