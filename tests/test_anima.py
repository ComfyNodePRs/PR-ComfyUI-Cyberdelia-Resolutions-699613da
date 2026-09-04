from __future__ import annotations

import unittest

from anima_alignment_nodes import _round_up
from anima_resolutions import AnimaResolutions


class AnimaResolutionTests(unittest.TestCase):
    def test_resolution_node_returns_selected_dimensions(self):
        self.assertEqual(
            AnimaResolutions().get_dimensions("1280", "1024x1536 (2:3)"),
            (1280, 1024, 1536),
        )

    def test_alignment_rounds_up_to_multiple(self):
        self.assertEqual(_round_up(1025, 32), 1056)
        self.assertEqual(_round_up(1024, 32), 1024)


if __name__ == "__main__":
    unittest.main()
