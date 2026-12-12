"""LF bench sizing only. SI units. No connection to station or display."""
import math
import unittest
import sys


def margin(distance, seat, reserve, width, half_angle):
    """Conservative full-aperture horizontal ray model, no repeated lobes."""
    return distance * math.tan(math.radians(half_angle)) - width / 2 - abs(seat) - reserve


def budget():
    width = .6858 * 16 / math.hypot(16, 9)
    watts = (80 + 180 + 20) / .90
    return {
        "width_m": width,
        "height_m": width * 9 / 16,
        "seat_margin_m": margin(2.1, .32, .10, width, 20),
        "minimum_distance_m": (width / 2 + .32 + .10) / math.tan(math.radians(20)),
        "adjacent_view_shift_mm": 40 * math.tan(math.radians(53 / 95)),
        "panel_active_Gbps": 5120 * 2880 * 60 * 24 / 1e9,
        "view_render_Gsamples_s": 96 * 512 * 288 * 60 / 1e9,
        "input_W": watts,
        "two_hours_kWh": watts * 2 / 1000,
        "air_L_s_at_350W": 350 / (1.2 * 1005 * 10) * 1000,
        "full_scale_directional_Gbps": 1920 * 2160 * 96 * 90 * 24 / 1e9,
    }


class Checks(unittest.TestCase):
    def test_seats(self):
        for seat in (-.32, .32):
            self.assertGreater(margin(2.1, seat, .10, .598, 20), 0)
            self.assertLess(margin(1.8, seat, .10, .598, 20), 0)
            self.assertLess(margin(2.1, seat, .10, .598, 18), 0)

    def test_energy(self):
        b = budget()
        self.assertLess(b["input_W"], 350)
        self.assertAlmostEqual(b["two_hours_kWh"], .62222, places=4)
        self.assertAlmostEqual(b["air_L_s_at_350W"], 29.02, places=1)

    def test_sampling(self):
        b = budget()
        self.assertAlmostEqual(b["panel_active_Gbps"], 21.234, places=2)
        self.assertLess(b["view_render_Gsamples_s"], .9)
        self.assertAlmostEqual(b["adjacent_view_shift_mm"], .39, places=2)
        self.assertAlmostEqual(b["full_scale_directional_Gbps"], 860, delta=1)


if __name__ == "__main__":
    if "--test" in sys.argv:
        unittest.main(argv=sys.argv[:1])
    else:
        for key, value in budget().items():
            print(f"{key} = {value:.5f}")
