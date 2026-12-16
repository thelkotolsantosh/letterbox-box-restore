import unittest
from restore import layout, restore


def run(box):
    return restore(dict(source=[8, 4], canvas=[4, 4], boxes=[box]))["detections"][0]


class Geometry(unittest.TestCase):
    def test_full(self):
        self.assertEqual(run([0, 1, 4, 3]), dict(status="ok", box=[0, 0, 8, 4]))

    def test_clip(self):
        self.assertEqual(run([-2, 0, 2.5, 2]), dict(status="clipped", box=[0, 0, 5, 2]))

    def test_touch(self):
        self.assertEqual(run([1, 0, 3, 1]), dict(status="outside", box=None))

    def test_portrait(self):
        self.assertEqual(layout([2, 4], [5, 4]), (1, 0, 2, 4))

    def test_half_up(self):
        self.assertEqual(layout([4, 2], [5, 5]), (0, 1, 5, 3))

    def test_extreme(self):
        self.assertEqual(layout([100, 1], [2, 2]), (0, 0, 2, 1))

    def test_bad_size(self):
        for size in [[True, 1], [0, 3], None]:
            with self.assertRaises(ValueError):
                layout(size, [4, 4])

    def test_bad_boxes(self):
        for box in [[1, 0, 1, 3], [0, 0, float("nan"), 2], [], [0, False, 1, 2]]:
            with self.assertRaises(ValueError):
                run(box)
