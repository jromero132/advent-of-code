# Copyright (c) 2026 - Jose A. Romero (jromero132)

"""Advent of Code 2019 - Day 23, Task 2.

URL: https://adventofcode.com/2019/day/23
Author: Jose A. Romero
"""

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


PACKET_SIZE = 3
NAT_ADDRESS = 255
Packet = tuple[int, int, int]


def poll(computer: Intcode, buffer: list[int]) -> tuple[list[Packet], bool]:
    """Drain real input and output, then let an empty read consume one minus-one value.

    Args:
        computer: The network interface computer.
        buffer: The mutable, possibly incomplete output packet.

    Returns:
        Complete outgoing packets and whether real input or any output was processed.
    """
    active = bool(computer.inputs)
    packets = []
    for empty_read in (False, True):
        if empty_read:
            computer.inputs.append(-1)

        while (value := computer.run()) is not None:
            active = True
            buffer.append(value)
            if len(buffer) == PACKET_SIZE:
                packets.append(tuple(buffer))
                buffer.clear()

        if computer.halted:
            break

    return packets, active


class Network:
    """Route Intcode packets while recording the NAT and the first special packet."""

    def __init__(self, program: list[int], size: int) -> None:
        """Create independently addressed computers.

        Args:
            program: The network interface controller program.
            size: The number of computers.
        """
        self.computers = [Intcode(program, (address,)) for address in range(size)]
        self.buffers = [[] for _ in self.computers]
        self.nat: tuple[int, int] | None = None
        self.first_y: int | None = None

    def deliver(self, packet: Packet) -> None:
        """Deliver a packet to a computer or retain it in the NAT.

        Args:
            packet: The destination, X and Y values.
        """
        destination, x, y = packet
        if destination == NAT_ADDRESS:
            self.nat = x, y
            if self.first_y is None:
                self.first_y = y

        elif 0 <= destination < len(self.computers):
            self.computers[destination].inputs.extend((x, y))

        else:
            message = f"Unknown network address: {destination}"
            raise ValueError(message)

    def cycle(self) -> bool:
        """Poll each computer and route its packets before polling the next.

        Returns:
            Whether the network is idle, with no pending input or partial output.
        """
        active = False
        for computer, buffer in zip(self.computers, self.buffers, strict=True):
            packets, worked = poll(computer, buffer)
            active |= worked
            for packet in packets:
                self.deliver(packet)
        return not active and not any(computer.inputs for computer in self.computers) and not any(self.buffers)


def run_network(program: list[int], *, repeated: bool = False, size: int = 50) -> int:
    """Find the first NAT-bound Y value or the first consecutively reinjected Y value.

    Args:
        program: The network interface controller program.
        repeated: Whether to enable NAT reinjection on idle cycles.
        size: The number of network computers.

    Returns:
        The requested special packet's Y value.
    """
    network = Network(program, size)
    previous = None
    while True:
        idle = network.cycle()
        if not repeated and network.first_y is not None:
            return network.first_y

        if repeated and idle and network.nat is not None:
            x, y = network.nat
            if previous == y:
                return y
            network.computers[0].inputs.extend((x, y))
            previous = y


def main() -> None:
    """Main entry point.

    Reuse packet routing and idle detection until the NAT reinjects the same Y twice in a row.
    """
    print(run_network(list(map(int, sys.stdin.read().strip().split(","))), repeated=True))


if __name__ == "__main__":
    main()
