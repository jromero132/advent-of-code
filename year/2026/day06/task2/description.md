# --- Part Two ---

Based on your analysis, the Elves start to untangle the giant grid of lights and wires. Directly connected lights are all the same distance apart, and the wires neatly form squares with lights at the corners. However, they quickly realize a new problem: they don't know the correct orientation for the grid!

Fortunately, the lighting system also comes with a method that can be used to set up the grid in exactly the correct orientation by putting the lights with IDs `1`, `2`, and `3` at specific [coordinates](https://en.wikipedia.org/wiki/Cartesian_coordinate_system):
    - The light with ID `1` goes at coordinates `47,30`.
    - The light with ID `2` goes at coordinates `29,59`.
    - The light with ID `3` goes at coordinates `56,35`.

After flipping and rotating the grid appropriately to line up those lights at the necessary positions, the lighting system is correctly oriented.

In the above example, if you were to instead place the light with ID `1` at `11,20`, place the light with ID `2` at `10,22`, and place the light with ID `3` at `12,20`, then the light with ID `7` would end up at coordinates `**12,22**`. (This example uses much smaller coordinates for light IDs `1`, `2`, and `3` because it unfolds into a much smaller shape than your actual input. Your actual input should use the three coordinates in the list above.)

Once the lighting system is correctly positioned, **what are the coordinates of the light with ID `2026`?**
