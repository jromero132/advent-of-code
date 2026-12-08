# Copyright (c) 2023 - Jose A. Romero (jromero132)

"""Advent of Code 2023 - Day 20, Task 2.

URL: https://adventofcode.com/2023/day/20
Author: Jose A. Romero
"""

import sys
from enum import Enum
from math import lcm

# Note: This approach assumes that there is only one module that outputs to
# "rx" and it is a conjunction module. The module that outputs to "rx" is the
# real target module.

# Besides this, there are only 4 modules that output to the target module
# and these 4 modules are actually 4 independent cyclical subgraphs that all
# feed into the "rx" module.

# So the problem can be simplified to "when do all the 4 modules pointing to
# rx send a high pulse in the same round?". So we can track the cycles' length
# and compute their least common multiple (LCM).


class ModuleState(Enum):
    """Represent a flip-flop module's off or on state."""

    OFF = 0
    ON = 1


class Pulse(Enum):
    """Represent a low or high pulse in the module network."""

    LOW = 0
    HIGH = 1


class Module:
    """Store a pulse module's connections, state and remembered input pulses."""

    def __init__(self, line: str) -> None:
        """Parse a module definition and initialize its pulse-processing state.

        Args:
            line: The module name, type prefix and destination list.
        """
        self.name, dest = line.strip("\n").split(" -> ")
        self.inp = {}  # input modules (name: Module)
        self.out = dest.split(", ") if dest else []

        self.typ = ""
        self.state = None

        # For conjunction modules, memory of last pulse from each input
        self.memory = None

        if self.name[0] in "%&":
            self.typ, self.name = self.name[0], self.name[1:]

            if self.typ == "%":
                self.state = ModuleState.OFF

            else:
                self.memory = {}  # input_name: Pulse


def build_modules(lines: list[str]) -> tuple[dict[str, Module], str | None]:
    """Connect the module network and initialize conjunction input memories.

    Args:
        lines: The module definitions from the puzzle input.

    Returns:
        The connected modules and the name of the module feeding rx.
    """
    modules = {}
    for line in lines:
        m = Module(line.strip())
        modules[m.name] = m

    end_modules = {}
    target_module = None
    for m in modules.values():
        if "rx" in m.out:
            target_module = m.name

        for i in range(len(m.out)):
            if m.out[i] in modules:
                m_out = modules[m.out[i]]
                m.out[i] = m_out
                m_out.inp[m.name] = m

            else:
                end_modules[m.out[i]] = m.out[i] = Module(f"{m.out[i]} -> ")

    # Initialize conjunction module memories to LOW for each input
    for m in modules.values():
        if m.typ == "&":
            for inp_name in m.inp:
                m.memory[inp_name] = Pulse.LOW

    modules = {**modules, **end_modules}
    return modules, target_module


def get_output_pulse(module: Module, pulse: Pulse) -> Pulse | None:
    """Update a module's state and determine its outgoing pulse.

    Args:
        module: The module receiving the pulse.
        pulse: The received pulse level.

    Returns:
        The outgoing pulse, or None when a flip-flop ignores a high pulse.
    """
    if module.typ == "%" and pulse == Pulse.HIGH:
        return None
    if module.typ == "%":
        pulse = Pulse.LOW if module.state == ModuleState.ON else Pulse.HIGH
        module.state = ModuleState.ON if module.state == ModuleState.OFF else ModuleState.OFF
    elif module.typ == "&":
        pulse = Pulse.LOW if all(v == Pulse.HIGH for v in module.memory.values()) else Pulse.HIGH
    return pulse


def main() -> None:
    """Main entry point.

    Track upstream pulse cycles and compute when the receiver gets its target pulse.
    """
    modules, target_module = build_modules(list(sys.stdin))
    cycles = dict.fromkeys(modules[target_module].inp, 0)
    n_cycles = 0

    while not all(cycles.values()):
        n_cycles += 1
        queue = [(modules["broadcaster"], Pulse.LOW)]

        while queue:
            module, pulse = queue.pop(0)

            pulse = get_output_pulse(module, pulse)
            if pulse is None:
                continue

            if (
                module.typ == "&"
                and module.name == target_module
                and any(v == Pulse.HIGH for v in module.memory.values())
            ):
                for m in module.memory:
                    if module.memory[m] == Pulse.HIGH and cycles[m] == 0:
                        cycles[m] = n_cycles

            for m in module.out:
                queue.append((m, pulse))

                if m.typ == "&":
                    m.memory[module.name] = pulse

    print(lcm(*cycles.values()))


if __name__ == "__main__":
    main()
