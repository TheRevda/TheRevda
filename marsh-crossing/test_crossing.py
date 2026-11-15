import unittest
from crossing import State, TIDE, moves


class CrossingTests(unittest.TestCase):
    def test_every_start_has_a_win_and_a_loss(self):
        for phase in range(len(TIDE)):
            pending = [State(start_phase=phase)]
            outcomes = set()
            while pending:
                state = pending.pop()
                self.assertTrue(0 <= state.stamina <= 4)
                children = moves(state)
                if not children:
                    outcomes.add(state.outcome)
                for child in children.values():
                    self.assertEqual(child.turn, state.turn + 1)
                    pending.append(child)
            self.assertEqual(outcomes, {"Nest reached", "Nightfall"})

    def test_channel_rules_apply_in_both_directions(self):
        for location, destination in [("reedbed", "channel"), ("channel", "island")]:
            self.assertNotIn(destination, moves(State(location, start_phase=2)))
            self.assertEqual(moves(State(location, start_phase=1))[destination].stamina, 1)

    def test_final_turn_arrival(self):
        self.assertEqual(moves(State("ridge", 2, 4))["island"].outcome, "Nest reached")
        self.assertNotIn("island", moves(State("ridge", 1, 4)))


if __name__ == "__main__":
    unittest.main()
