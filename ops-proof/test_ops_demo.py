import unittest

from ops_demo import JOBS, Queue, RULES, export_graph


class QueueTests(unittest.TestCase):
    def setUp(self):
        self.queue = Queue()

    def test_completion_requires_approval(self):
        with self.assertRaisesRegex(ValueError, "pending"):
            self.queue.apply("review", "complete")
        self.assertEqual(self.queue.states["review"], "pending")
        self.assertEqual(self.queue.receipts, [])

    def test_approval_then_completion_records_both_states(self):
        self.queue.apply("review", "approve")
        receipt = self.queue.apply("review", "complete")
        self.assertEqual((receipt.before, receipt.after), ("approved", "completed"))
        self.assertEqual(len(self.queue.receipts), 2)

    def test_held_item_must_be_reopened(self):
        self.queue.apply("access", "hold")
        with self.assertRaises(ValueError):
            self.queue.apply("access", "approve")
        self.queue.apply("access", "reopen")
        self.assertEqual(self.queue.states["access"], "pending")

    def test_other_job_is_unchanged(self):
        self.queue.apply("review", "approve")
        self.assertEqual(self.queue.states["access"], "pending")

    def test_completed_job_rejects_repeat_action(self):
        self.queue.apply("review", "approve")
        self.queue.apply("review", "complete")
        with self.assertRaises(ValueError):
            self.queue.apply("review", "complete")

    def test_unknown_job_rejected(self):
        with self.assertRaisesRegex(ValueError, "Unknown job"):
            self.queue.apply("unknown", "approve")

    def test_graph_all_edges_match_python(self):
        graph = export_graph()
        self.assertEqual(len(graph["states"]), len(RULES) ** len(JOBS))
        for entry in graph["states"].values():
            expected = {
                f"{job}:{action}" for job, state in entry["states"].items()
                for action in RULES[state]
            }
            self.assertEqual(set(entry["moves"]), expected)
            for move, result in entry["moves"].items():
                queue = Queue()
                queue.states = entry["states"].copy()
                queue.apply(*move.split(":"))
                self.assertEqual(queue.states, graph["states"][result["next"]]["states"])


if __name__ == "__main__":
    unittest.main()
