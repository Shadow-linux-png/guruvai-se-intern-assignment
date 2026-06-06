import unittest
import sys
import os

# Add the src directory to the path
sys.path.insert(
    0,
    os.path.join(os.path.dirname(__file__), "..", "src")
)

from event_scheduler import can_attend_all, min_rooms_required


class TestEventScheduler(unittest.TestCase):

    # ---------------------------
    # Tests for can_attend_all()
    # ---------------------------

    def test_can_attend_all_normal_case(self):
        """No overlap between meetings."""
        events = [(9, 10), (10, 11), (11, 12)]
        self.assertTrue(can_attend_all(events))

    def test_can_attend_all_overlap_case(self):
        """Meetings overlap."""
        events = [(9, 11), (10, 12)]
        self.assertFalse(can_attend_all(events))

    def test_can_attend_all_empty_list(self):
        """Empty schedule."""
        self.assertTrue(can_attend_all([]))

    def test_can_attend_all_single_meeting(self):
        """Only one meeting."""
        self.assertTrue(can_attend_all([(9, 10)]))

    def test_can_attend_all_unsorted_input(self):
        """Function should work even if events are unsorted."""
        events = [(11, 12), (9, 10), (10, 11)]
        self.assertTrue(can_attend_all(events))

    def test_adjacent_events_not_overlap(self):
        """
        Adjacent meetings are not overlaps.
        Example:
        (9,10) and (10,11)
        """
        events = [(9, 10), (10, 11), (11, 12)]
        self.assertTrue(can_attend_all(events))

    # ---------------------------
    # Tests for min_rooms_required()
    # ---------------------------

    def test_min_rooms_no_overlap(self):
        """Only one room needed."""
        events = [(1, 3), (3, 5), (5, 7)]
        self.assertEqual(min_rooms_required(events), 1)

    def test_min_rooms_multiple_overlap(self):
        """Three simultaneous meetings."""
        events = [(1, 4), (2, 5), (3, 6)]
        self.assertEqual(min_rooms_required(events), 3)

    def test_min_rooms_heavy_overlap(self):
        """All meetings overlap."""
        events = [(1, 5), (2, 6), (3, 7), (4, 8)]
        self.assertEqual(min_rooms_required(events), 4)

    def test_min_rooms_example_from_spec(self):
        """Example provided in assignment."""
        events = [(1, 4), (2, 5), (7, 9)]
        self.assertEqual(min_rooms_required(events), 2)

    def test_min_rooms_empty_list(self):
        """Empty schedule requires no rooms."""
        self.assertEqual(min_rooms_required([]), 0)

    def test_same_start_time(self):
        """Meetings starting together need separate rooms."""
        events = [(9, 10), (9, 11)]
        self.assertEqual(min_rooms_required(events), 2)

    def test_nested_events(self):
        """One long meeting contains smaller meetings."""
        events = [
            (1, 10),
            (2, 3),
            (4, 5),
            (6, 7)
        ]
        self.assertEqual(min_rooms_required(events), 2)

    def test_adjacent_events_single_room(self):
        """Adjacent meetings should reuse the same room."""
        events = [
            (9, 10),
            (10, 11),
            (11, 12)
        ]
        self.assertEqual(min_rooms_required(events), 1)


if __name__ == "__main__":
    unittest.main()