import json
import math
from pathlib import Path
import subprocess
import sys
import unittest

from garrett_cummins import Channel, exit_control, fixed_inflow, optimal_exit, optimal_inflow


def channel(blockage: float, depth: float = 20.0) -> Channel:
    return Channel(100.0 * blockage, 100.0, depth)


class GarrettCumminsTests(unittest.TestCase):
    def assert_close(self, actual: float, expected: float, tolerance: float = 2e-12) -> None:
        self.assertTrue(
            math.isclose(actual, expected, rel_tol=tolerance, abs_tol=tolerance),
            f"{actual} != {expected}",
        )

    def test_balances_over_blockages_and_loads(self):
        for blockage in (1e-12, 0.01, 0.2, 0.5, 0.8, 0.999, 1.0 - 1e-12):
            geometry = channel(blockage)
            for ratio in (0.0, 1e-10, 0.05, 1 / 3, 0.5, 0.8, 1 - 1e-12, 1.0):
                for result in (
                    fixed_inflow(geometry, 2.0, ratio), exit_control(geometry, 0.2, ratio)
                ):
                    with self.subTest(blockage=blockage, ratio=ratio, mode=result.scenario):
                        self.assert_close(result.a3_m2 + result.a4_m2, 100.0)
                        for name, residual in vars(result.balances).items():
                            self.assertLess(abs(residual), 3e-15, name)

    def test_fixed_inflow_optimum_agrees_with_closed_forms(self):
        for blockage in (1e-10, 0.2, 0.5, 0.8, 0.99):
            with self.subTest(blockage=blockage):
                result = optimal_inflow(channel(blockage), 2.0)
                self.assert_close(result.u3_m_s / result.u0_m_s, 1 / 3)
                self.assert_close(result.u1_m_s / result.u0_m_s, 2 / (3 * (1 + blockage)))
                self.assert_close(result.u4_m_s / result.u0_m_s, (3 + blockage) / (3 * (1 - blockage)))
                self.assert_close(result.cp_u0, 16 / (27 * (1 - blockage)**2))
                self.assert_close(result.cd_u0, 4 * (1 + blockage) / (9 * (1 - blockage)**2))

    def test_fixed_inflow_optimum_exceeds_grid(self):
        for blockage in (0.02, 0.2, 0.5, 0.95):
            geometry = channel(blockage)
            optimum = optimal_inflow(geometry, 2.0)
            for index in range(101):
                point = fixed_inflow(geometry, 2.0, index / 100)
                self.assertGreaterEqual(optimum.power_w, point.power_w)

    def test_fixed_inflow_betz_limit(self):
        result = optimal_inflow(channel(1e-12), 2.0)
        self.assert_close(result.cp_u0, 16 / 27)
        self.assert_close(result.u1_m_s / result.u0_m_s, 2 / 3)
        self.assert_close(result.power_w / result.reference_power_w, 2 / 3)

    def test_exit_optimum_reference_values(self):
        # Valores de la tabla de la etapa 1, redondeados a cuatro decimales.
        for blockage, expected in (
            (0.2, (0.8621, 0.6503, 0.4853, 0.4971)),
            (0.5, (0.7350, 0.6170, 0.5379, 0.4385)),
            (0.8, (0.6354, 0.5915, 0.5648, 0.4028)),
        ):
            with self.subTest(blockage=blockage):
                result = optimal_exit(channel(blockage), 0.2)
                actual = (result.u0_m_s / result.u4_m_s, result.u1_m_s / result.u4_m_s,
                          result.u3_m_s / result.u4_m_s, result.cp_u4)
                for value, reference in zip(actual, expected):
                    self.assertAlmostEqual(value, reference, places=4)
                self.assertIsNone(result.reference_power_w)
                self.assertIsNone(result.mixing_loss_w)

    def test_exit_optimum_exceeds_grid(self):
        for blockage in (0.02, 0.2, 0.5, 0.95):
            geometry = channel(blockage)
            optimum = optimal_exit(geometry, 0.2)
            for index in range(101):
                point = exit_control(geometry, 0.2, index / 100)
                self.assertGreaterEqual(optimum.power_w, point.power_w)

    def test_exit_control_limits(self):
        open_flow = optimal_exit(channel(1e-12), 0.2)
        complete_fence = optimal_exit(channel(1 - 1e-12), 0.2)
        self.assert_close(open_flow.cp_u4, 16 / 27)
        self.assert_close(complete_fence.cp_u4, 2 / (3 * math.sqrt(3)))
        self.assert_close(complete_fence.u3_m_s / complete_fence.u4_m_s, 1 / math.sqrt(3))

    def test_two_scenarios_agree_at_same_operating_point(self):
        geometry = channel(0.4)
        inlet = fixed_inflow(geometry, 1.7, 0.25)
        outlet = exit_control(
            geometry, inlet.u4_m_s**2 / (2 * geometry.gravity_m_s2),
            inlet.u3_m_s / inlet.u4_m_s,
        )
        for name in ("u0_m_s", "u1_m_s", "u3_m_s", "u4_m_s", "a3_m2",
                     "thrust_n", "power_w", "relative_drawdown"):
            self.assert_close(getattr(inlet, name), getattr(outlet, name))

    def test_pressure_sign_mixing_and_validity(self):
        blockage = 0.2
        result = optimal_inflow(channel(blockage), 2.0)
        expected = 4 * blockage * (3 - blockage) / (9 * (1 - blockage)**2)
        self.assertGreater(result.p0_minus_p4_pa, result.p5_minus_p4_pa)
        self.assertGreater(result.p5_minus_p4_pa, 0.0)
        self.assert_close(result.relative_drawdown, expected * result.upstream_froude**2)
        self.assert_close(result.reference_power_w, result.power_w + result.mixing_loss_w)
        self.assert_close(
            result.reference_power_w,
            result.total_flow_m3_s * (result.p0_minus_p4_pa - result.p5_minus_p4_pa),
        )
        shallow = optimal_inflow(channel(blockage, depth=10.0), 2.0)
        self.assert_close(shallow.relative_drawdown, 2 * result.relative_drawdown)

    def test_zero_power_endpoints(self):
        geometry = channel(0.2)
        for unloaded in (fixed_inflow(geometry, 2.0, 1.0), exit_control(geometry, 0.2, 1.0)):
            self.assertEqual(unloaded.u0_m_s, unloaded.u4_m_s)
            self.assertEqual(unloaded.thrust_n, 0.0)
            self.assertEqual(unloaded.power_w, 0.0)
            self.assertEqual(unloaded.relative_drawdown, 0.0)
        for stalled in (fixed_inflow(geometry, 2.0, 0.0), exit_control(geometry, 0.2, 0.0)):
            self.assertEqual(stalled.power_w, 0.0)
            self.assertEqual(stalled.rotor_flow_m3_s, 0.0)
            self.assertGreater(stalled.thrust_n, 0.0)

    def test_invalid_inputs(self):
        for areas in ((0.0, 100.0), (100.0, 100.0), (101.0, 100.0)):
            with self.assertRaises(ValueError):
                Channel(*areas, depth_m=20.0)
        for depth in (0.0, math.inf, math.nan):
            with self.assertRaises(ValueError):
                Channel(20.0, 100.0, depth_m=depth)
        geometry = channel(0.2)
        with self.assertRaises(ValueError):
            fixed_inflow(geometry, 2.0, math.nan)
        with self.assertRaises(ValueError):
            fixed_inflow(geometry, 0.0, 0.5)
        with self.assertRaises(ValueError):
            exit_control(geometry, 0.2, 1.1)
        with self.assertRaises(ValueError):
            optimal_exit(geometry, -0.2)

    def test_cli_in_both_modes(self):
        script = Path(__file__).with_name("garrett_cummins.py")
        for mode, speed_option, speed in (("entrada", "--u0", "2"), ("salida", "--head", "0.2")):
            command = [sys.executable, str(script), mode, "--rotor-area", "20",
                       "--channel-area", "100", "--depth", "20", speed_option, speed]
            for flags in (("--optimize",), ("--wake-ratio", "0.5")):
                process = subprocess.run(command + list(flags), check=True, capture_output=True, text=True)
                result = json.loads(process.stdout)
                self.assertEqual(result["scenario"], mode)
                self.assertGreater(result["power_w"], 0.0)


if __name__ == "__main__":
    unittest.main()
