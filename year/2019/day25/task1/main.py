# Copyright (c) 2026 - Jose A. Romero (jromero132)

"""Advent of Code 2019 - Day 25, Task 1.

URL: https://adventofcode.com/2019/day/25
Author: Jose A. Romero
"""

import re
import sys
from collections import defaultdict, deque

INPUT_OPCODE = 3
JUMP_IF_TRUE = 5


class Intcode:
    """Run a resumable Intcode computer with sparse memory and queued input."""

    def __init__(self, program: list[int], inputs: tuple[int, ...] = ()) -> None:
        """Initialize an independent computer.

        Args:
            program: The initial memory cells.
            inputs: Values queued before execution begins.
        """
        self.memory = defaultdict(int, enumerate(program))
        self.inputs = deque(inputs)
        self.pointer = 0
        self.base = 0
        self.halted = False

    def copy(self) -> Intcode:
        """Clone the complete machine state.

        Returns:
            An independently mutable computer at the same instruction.
        """
        other = Intcode([])
        other.memory = self.memory.copy()
        other.inputs = self.inputs.copy()
        other.pointer, other.base, other.halted = self.pointer, self.base, self.halted
        return other

    def address(self, offset: int) -> int:
        """Resolve a parameter's position, immediate or relative address.

        Args:
            offset: The one-based parameter position.

        Returns:
            The effective memory address.
        """
        mode = self.memory[self.pointer] // 10 ** (offset + 1) % 10
        match mode:
            case 0:
                return self.memory[self.pointer + offset]

            case 1:
                return self.pointer + offset

            case 2:
                return self.base + self.memory[self.pointer + offset]

            case _:
                message = f"Unknown parameter mode: {mode}"
                raise ValueError(message)

    def arithmetic(self, opcode: int) -> None:
        """Execute arithmetic and comparison instructions.

        Args:
            opcode: The current operation number.
        """
        left, right = self.memory[self.address(1)], self.memory[self.address(2)]
        match opcode:
            case 1:
                value = left + right

            case 2:
                value = left * right

            case 7:
                value = int(left < right)

            case 8:
                value = int(left == right)

            case _:
                message = f"Unknown arithmetic opcode: {opcode}"
                raise ValueError(message)

        self.memory[self.address(3)] = value
        self.pointer += 4

    def execute(self, opcode: int) -> int | None:
        """Execute one instruction, returning an output only when one is emitted.

        Args:
            opcode: The current operation number.

        Returns:
            An emitted value, or no output.
        """
        match opcode:
            case 1 | 2 | 7 | 8:
                self.arithmetic(opcode)

            case 3:
                self.memory[self.address(1)] = self.inputs.popleft()
                self.pointer += 2

            case 4:
                value = self.memory[self.address(1)]
                self.pointer += 2
                return value

            case 5 | 6:
                condition = self.memory[self.address(1)] != 0
                self.pointer = (
                    self.memory[self.address(2)] if condition == (opcode == JUMP_IF_TRUE) else self.pointer + 3
                )

            case 9:
                self.base += self.memory[self.address(1)]
                self.pointer += 2

            case 99:
                self.halted = True

            case _:
                message = f"Unknown Intcode opcode: {opcode}"
                raise ValueError(message)

        return None

    def run(self, inputs: tuple[int, ...] = ()) -> int | None:
        """Resume until output, an unavailable input or a halt.

        Args:
            inputs: Additional values appended to the input queue.

        Returns:
            The next output, or no value when blocked or halted.
        """
        self.inputs.extend(inputs)
        while not self.halted:
            opcode = self.memory[self.pointer] % 100
            if opcode == INPUT_OPCODE and not self.inputs:
                return None

            value = self.execute(opcode)
            if value is not None:
                return value

        return None


OPPOSITE = {"north": "south", "south": "north", "east": "west", "west": "east"}
DANGEROUS_ITEMS = {"escape pod", "giant electromagnet", "infinite loop", "molten lava", "photons"}
ASCII_LIMIT = 255


def access_code(text: str) -> int | None:
    """Extract the successful airlock message's keypad code.

    Args:
        text: The latest ASCII response.

    Returns:
        The access code, or no code before the airlock is unlocked.
    """
    match = re.search(r"typing (\d+) on the keypad", text)
    return int(match[1]) if match else None


def room_details(text: str) -> tuple[str, list[str], list[str]]:
    """Parse the last described room, ignoring earlier pressure-floor rejection text.

    Args:
        text: A movement response ending at a command prompt.

    Returns:
        The room name, exit directions and visible item names.

    Raises:
        ValueError: If the response contains no room description.
    """
    headings = list(re.finditer(r"^== (.+) ==$", text, re.MULTILINE))
    if not headings:
        message = "The adventure response contains no room description"
        raise ValueError(message)

    heading = headings[-1]
    room = text[heading.end() :]
    sections = []
    for label in ("Doors here lead:", "Items here:"):
        match = re.search(re.escape(label) + r"\n((?:- .+\n)+)", room)
        sections.append([line[2:] for line in match[1].splitlines()] if match else [])

    return heading[1], *sections


class Ship:
    """Explore the ship, gather safe items and search the checkpoint's inventory subsets."""

    def __init__(self, program: list[int]) -> None:
        """Initialize the droid and its discovered room graph.

        Args:
            program: The adventure's Intcode.
        """
        self.computer = Intcode(program)
        self.graph: dict[str, dict[str, str]] = defaultdict(dict)
        self.visited: set[str] = set()
        self.inventory: list[str] = []
        self.checkpoint: tuple[str, str] | None = None

    def command(self, instruction: str = "") -> str:
        """Send a line and drain the response until the next prompt or halt.

        Args:
            instruction: A movement, item command or empty initial read.

        Returns:
            The complete response text.
        """
        if instruction:
            self.computer.inputs.extend(map(ord, instruction + "\n"))

        response = []
        while (value := self.computer.run()) is not None:
            response.append(chr(value) if value <= ASCII_LIMIT else str(value))

        return "".join(response)

    def take_items(self, items: list[str]) -> None:
        """Pick up every safe item without interacting with the ship's five fatal hazards.

        Args:
            items: The current room's item names.
        """
        for item in items:
            if item not in DANGEROUS_ITEMS:
                response = self.command("take " + item)
                if "You take the " in response:
                    self.inventory.append(item)

    def explore(self, text: str) -> int | None:
        """Depth-first-search unvisited exits and return to the current room afterward.

        Args:
            text: The current room description.

        Returns:
            An access code if exploration already finds the correct checkpoint inventory.
        """
        room, doors, items = room_details(text)
        self.visited.add(room)
        self.take_items(items)
        for direction in doors:
            if direction in self.graph[room]:
                continue

            response = self.command(direction)
            code = access_code(response)
            if code is not None:
                return code

            if "Alert!" in response:
                self.checkpoint = room, direction
                continue

            neighbor, _, _ = room_details(response)
            self.graph[room][direction] = neighbor
            self.graph[neighbor][OPPOSITE[direction]] = room

            if neighbor not in self.visited:
                code = self.explore(response)
                if code is not None:
                    return code

            self.command(OPPOSITE[direction])

        return None

    def navigate(self, source: str, target: str) -> None:
        """Follow a shortest known route between two rooms.

        Args:
            source: The current room.
            target: The destination room.

        Raises:
            ValueError: If no discovered route reaches the target.
        """
        frontier = deque([(source, [])])
        seen = {source}
        while frontier:
            room, path = frontier.popleft()
            if room == target:
                for direction in path:
                    self.command(direction)
                return

            for direction, neighbor in self.graph[room].items():
                if neighbor not in seen:
                    seen.add(neighbor)
                    frontier.append((neighbor, [*path, direction]))

        message = "No discovered route reaches the security checkpoint"
        raise ValueError(message)

    def unlock(self, source: str) -> int:
        """Try inventory subsets in Gray-code order, changing only one item between attempts.

        Args:
            source: The room occupied after exploration returns.

        Returns:
            The successful airlock access code.

        Raises:
            ValueError: If the checkpoint is missing or no inventory subset is accepted.
        """
        if self.checkpoint is None:
            message = "The ship has no discovered pressure-floor checkpoint"
            raise ValueError(message)

        room, direction = self.checkpoint
        self.navigate(source, room)
        for item in self.inventory:
            self.command("drop " + item)

        previous = 0
        for index in range(1 << len(self.inventory)):
            mask = index ^ (index >> 1)
            changed = previous ^ mask
            if changed:
                item = self.inventory[changed.bit_length() - 1]
                self.command(("take " if mask & changed else "drop ") + item)

            code = access_code(self.command(direction))
            if code is not None:
                return code

            previous = mask

        message = "No inventory subset passes the pressure floor"
        raise ValueError(message)


def solve_adventure(program: list[int]) -> int:
    """Explore an unknown ship and automatically solve its pressure-sensitive airlock.

    Args:
        program: The adventure's Intcode.

    Returns:
        The airlock's keypad code.
    """
    ship = Ship(program)
    initial = ship.command()
    code = access_code(initial)
    if code is not None:
        return code

    source, _, _ = room_details(initial)
    code = ship.explore(initial)
    return code if code is not None else ship.unlock(source)


def main() -> None:
    """Main entry point.

    Explore the text adventure, gather safe items and unlock the main airlock.
    """
    print(solve_adventure(list(map(int, sys.stdin.read().strip().split(",")))))


if __name__ == "__main__":
    main()
