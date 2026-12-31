import unittest

from traffic_controller import TrafficController


class TrafficControllerTests(unittest.TestCase):
    def setUp(self):
        self.controller = TrafficController()

    def test_starts_with_north_south_green(self):
        self.assertEqual(self.controller.phase, "NS_GREEN")
        self.assertEqual(
            self.controller.get_signal_states(),
            ("GREEN", "GREEN", "RED", "RED")
        )

    def test_fixed_mode_enters_yellow_after_fixed_green(self):
        self.controller.update(
            self.controller.fixed_green, self.empty_queues(), "FIXED"
        )
        self.assertEqual(self.controller.phase, "NS_YELLOW")

    def test_adaptive_mode_switches_when_opposing_queue_is_larger(self):
        queues = {
            "NORTH": 0, "SOUTH": 0,
            "EAST": 5, "WEST": 0
        }
        self.controller.update(self.controller.minimum_green, queues, "ADAPTIVE")
        self.assertEqual(self.controller.phase, "NS_YELLOW")

    def test_adaptive_mode_respects_maximum_green(self):
        self.controller.update(
            self.controller.maximum_green,
            self.empty_queues(),
            "ADAPTIVE"
        )
        self.assertEqual(self.controller.phase, "NS_YELLOW")

    def test_clearance_phases_precede_east_west_green(self):
        self.controller.update(8.0, self.empty_queues(), "FIXED")
        self.assertEqual(self.controller.phase, "NS_YELLOW")
        self.controller.update(2.0, self.empty_queues(), "FIXED")
        self.assertEqual(self.controller.phase, "ALL_RED_TO_EW")
        self.controller.update(1.0, self.empty_queues(), "FIXED")
        self.assertEqual(self.controller.phase, "EW_GREEN")
        self.assertEqual(
            self.controller.get_signal_states(),
            ("RED", "RED", "GREEN", "GREEN")
        )

    @staticmethod
    def empty_queues():
        return {"NORTH": 0, "SOUTH": 0, "EAST": 0, "WEST": 0}


if __name__ == "__main__":
    unittest.main()
