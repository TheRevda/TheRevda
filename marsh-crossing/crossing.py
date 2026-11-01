"""Marsh Crossing: a deterministic Fenrunner migration prototype. Python 3.10+."""
import argparse
from dataclasses import dataclass, replace

ROUTES = {
    "reedbed": ("Reedbed", {"ridge": 2, "channel": 1}),
    "ridge": ("Ridge", {"reedbed": 2, "island": 2}),
    "channel": ("Tidal channel", {"reedbed": 1, "island": 1}),
    "island": ("Nesting island", {}),
}
TIDE = ("low", "rising", "high", "falling")


@dataclass(frozen=True)
class State:
    location: str = "reedbed"
    stamina: int = 3
    turn: int = 0
    start_phase: int = 0

    @property
    def tide(self):
        return TIDE[(self.start_phase + self.turn) % len(TIDE)]

    @property
    def outcome(self):
        if self.location == "island":
            return "Nest reached"
        if self.turn >= 5:
            return "Nightfall"
        return "Migrating"


def moves(state):
    if state.outcome != "Migrating":
        return {}
    choices = {"wait": replace(state, turn=state.turn + 1,
                               stamina=min(4, state.stamina + 1))}
    for destination, base_cost in ROUTES[state.location][1].items():
        cost = base_cost
        if "channel" in (state.location, destination):
            if state.tide == "high":
                continue
            if state.tide == "rising":
                cost += 1
        if cost <= state.stamina:
            choices[destination] = replace(state, location=destination,
                                           turn=state.turn + 1, stamina=state.stamina - cost)
    return choices


def play(phase):
    state = State(start_phase=TIDE.index(phase))
    print("MARSH CROSSING\nGuide a Fenrunner to its nesting island in five turns.")
    print("Ridge legs cost 2. Channel legs cost 1, or 2 on a rising tide.")
    print("High tide closes the channel. Wait to regain 1 stamina, up to 4.")
    while state.outcome == "Migrating":
        print(f"\n{ROUTES[state.location][0]} · Turn {state.turn + 1}/5 · "
              f"Tide {state.tide} · Stamina {state.stamina}/4")
        choices = moves(state)
        for action, result in choices.items():
            print(f"  {action:<8} → {result.stamina} stamina")
        try:
            command = input("Move (or quit)> ").strip().lower()
        except EOFError:
            return
        if command == "quit":
            return
        if command in choices:
            state = choices[command]
        else:
            print("Choose a listed move.")
    print(f"{state.outcome} after {state.turn} turns.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--tide", choices=TIDE, default="low")
    play(parser.parse_args().tide)
