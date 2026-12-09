# --- Part Two ---

It still isn't clear where the remaining damaged traces need to go, so you analyze the components on the other side of the mainboard. After some careful scrutiny (and accidentally poking yourself at least once with a particularly sharp bit of wire), you determine that the machine will only function if every trace on the board forms **a single connected circuit**.

You'll need to deduce the shape of every damaged trace on the board so that all of the traces form a single giant closed loop. Consider again where the first example from above left off:
```
F-7#F7
L.....
F..JF.
L..7..
F.....
L-J#LJ
```

You can repair the rest of the damaged traces to make a single closed loop like this:
```
F-7#F7
L7|FJ|
FJLJFJ
L7F7L7
FJ|L7|
L-J#LJ
```

Printing the above mainboard would take `**662985**` microseconds.

The larger example mainboard from above can be repaired like this:
```
F7F-7F7F-7
|||FJ||L7|
||||FJL-J|
|LJLJF---J
L--7#L---7
F--JF-7F7|
|F7#L7||||
|||F7|LJLJ
|||||L---7
LJLJL----J
```

This larger mainboard would take `**2663193**` microseconds to print.

Figure out how to fully repair every damaged trace in the soft serve machine's mainboard. **How many microseconds would it take to print?**
