# --- Part Two ---

You and the other Elves head over to the location you identified. However, instead of finding the official North Pole hard copy of pi, you only find a book titled "Warehouse Logistics Software Operation Manual".

According to the manual, someone misremembered what the logistics software actually does. Rather than taking an item number and returning its location ID, **the logistics software actually takes a location ID and returns the item number of the item stored there**.

Location IDs are integers, but are otherwise unconstrained; they can even be negative! The Elves need the complete hard copy of pi and can't afford to miss any pieces, so you need to figure out **every** location ID which produces the item number of the hard copy, `2026`.

In the above example, there are exactly `**40**` location IDs which produce item number `2026`:
```
412, 415, 416, 421, 422, 423, 424, 429, 430, 433, 438, 441, 442, 447,
448, 449, 450, 455, 456, 459, 460, 463, 464, 469, 470, 471, 472, 477,
478, 481, 486, 489, 490, 495, 496, 497, 498, 503, 504, 507
```

**How many location IDs produce item number `2026`?**
