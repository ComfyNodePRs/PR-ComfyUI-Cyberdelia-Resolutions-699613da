from __future__ import annotations

import re
import unittest
from pathlib import Path

import anima_alignment_nodes
import anima_resolutions
from anima_resolutions import AnimaResolutions

PRESET = re.compile(r"^(\d+)x(\d+) \((\d+):(\d+)\)$")
JS_FILE = Path(__file__).resolve().parent.parent / "js" / "anima_resolutions.js"


def js_resolutions():
    """Read the bucket table that the frontend uses to filter the ratio list."""
    source = JS_FILE.read_text(encoding="utf-8")
    table = source.split("const RESOLUTIONS = {", 1)[1].split("};", 1)[0]
    buckets = {}
    for bucket, body in re.findall(r'"(\d+)":\s*\[(.*?)\]', table, re.DOTALL):
        buckets[bucket] = re.findall(r'"([^"]+)"', body)
    return buckets


class ResolutionTests(unittest.TestCase):
    def test_existing_workflow_ids_use_new_display_names(self):
        for module, node_id, display_name in (
            (anima_resolutions, "AnimaResolutions", "Cyberdelia Resolutions"),
            (anima_alignment_nodes, "AnimaDetailerAlignHook", "Cyberdelia Detailer Align Hook"),
            (
                anima_alignment_nodes,
                "AnimaImageScaleByMultiple",
                "Cyberdelia Image Scale By Multiple",
            ),
        ):
            with self.subTest(node_id=node_id):
                node = module.NODE_CLASS_MAPPINGS[node_id]
                self.assertEqual(node.CATEGORY, "Cyberdelia/Resolutions")
                self.assertEqual(module.NODE_DISPLAY_NAME_MAPPINGS[node_id], display_name)

    def test_resolution_node_returns_selected_dimensions(self):
        self.assertEqual(
            AnimaResolutions().get_dimensions("1280", "1024x1536 (2:3)"),
            (1280, 1024, 1536),
        )

    def test_four_five_presets(self):
        node = AnimaResolutions()
        ratios = node.INPUT_TYPES()["required"]["ratio"][0]
        for bucket, short, long in (
            ("1024", 896, 1120),
            ("1280", 1152, 1440),
            ("1536", 1344, 1680),
        ):
            for width, height, ratio in ((short, long, "4:5"), (long, short, "5:4")):
                preset = f"{width}x{height} ({ratio})"
                with self.subTest(bucket=bucket, preset=preset):
                    self.assertIn(preset, node.RESOLUTIONS[bucket])
                    self.assertIn(preset, ratios)
                    self.assertEqual(
                        node.get_dimensions(bucket, preset), (int(bucket), width, height)
                    )

    def test_presets_match_their_ratio_and_multiple_of_16(self):
        for bucket, presets in AnimaResolutions.RESOLUTIONS.items():
            for preset in presets:
                with self.subTest(bucket=bucket, preset=preset):
                    match = PRESET.match(preset)
                    self.assertIsNotNone(match)
                    width, height, ratio_w, ratio_h = map(int, match.groups())
                    self.assertEqual(width * ratio_h, height * ratio_w)
                    self.assertEqual(width % 16, 0)
                    self.assertEqual(height % 16, 0)

    def test_frontend_table_matches_python_table(self):
        self.assertEqual(js_resolutions(), AnimaResolutions.RESOLUTIONS)

    def test_default_ratio_is_available(self):
        inputs = AnimaResolutions.INPUT_TYPES()["required"]
        ratios, options = inputs["ratio"]
        default_group = inputs["resolution"][1]["default"]
        self.assertEqual(options["default"], "1024x1024 (1:1)")
        self.assertIn(options["default"], AnimaResolutions.RESOLUTIONS[default_group])
        self.assertIn(options["default"], ratios)
        self.assertEqual(len(ratios), len(set(ratios)))

    def test_alignment_rounds_up_to_multiple(self):
        self.assertEqual(anima_alignment_nodes._round_up(1025, 32), 1056)
        self.assertEqual(anima_alignment_nodes._round_up(1024, 32), 1024)


if __name__ == "__main__":
    unittest.main()
