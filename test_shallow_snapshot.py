
import unittest


class SnapshotExperiment(unittest.TestCase):

    def test_shallow_copy_should_preserve_original_tags(self):
        customer = {
            "id": 1,
            "name": "Sara",
            "tags": ["VIP", "Active"]
        }

        snapshot = customer.copy()

        customer["tags"].append("New")

        # Expected: snapshot should remain unchanged.
        self.assertEqual(
            snapshot["tags"],
            ["VIP", "Active"]
        )


if __name__ == "__main__":
    unittest.main()
