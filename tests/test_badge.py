import ast
from pathlib import Path
import unittest


APP = Path(__file__).resolve().parents[1] / "badge/apps/badge/__init__.py"


class BadgeGraphTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        tree = ast.parse(APP.read_text())
        function = next(node for node in tree.body
                        if isinstance(node, ast.FunctionDef)
                        and node.name == "visible_week_range")
        cls.namespace = {
            "GRAPH_WEEKS": 53,
            "TILE_SIZE": 33,
            "TILE_STEP": 37,
        }
        exec(compile(ast.Module(body=[function], type_ignores=[]),
                     str(APP), "exec"), cls.namespace)

    def visible_range(self, offset_x, width):
        return self.namespace["visible_week_range"](offset_x, width)

    def test_visible_range_is_bounded_and_excludes_offscreen_weeks(self):
        self.assertEqual(self.visible_range(0, 320), (0, 9))
        self.assertEqual(self.visible_range(820, 320), (22, 31))
        self.assertEqual(self.visible_range(1640, 320), (44, 53))

    def test_large_negative_or_positive_offsets_are_clamped(self):
        self.assertEqual(self.visible_range(-1000, 320), (0, 0))
        self.assertEqual(self.visible_range(10000, 320), (53, 53))


if __name__ == "__main__":
    unittest.main()
