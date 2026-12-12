import unittest

from src.v1.indices import SpectralIndices, spindex
from src.v1.SpectralIndex import parse_formula_variables


class Test(unittest.TestCase):
    """Tests for the Awesome List of Spectral Indices for Google Earth Engine."""

    def test_Indices(self):
        """Test the indices list"""
        self.assertIsInstance(spindex, SpectralIndices)

    def test_formula_variables(self):
        """Test formula variable extraction"""
        self.assertEqual(
            parse_formula_variables("g * (N - R) / (N + C1 * R - C2 * B + L)"),
            ["g", "N", "R", "C1", "C2", "B", "L"],
        )
        self.assertEqual(parse_formula_variables("max(N, R)"), ["N", "R"])

    def test_published_formulas(self):
        """Test formulas against the equations of their source papers"""
        # Sims & Gamon (2002) and Gitelson et al. (2002), RE1 = 705 nm,
        # RE2 = 750 nm, A = 445 nm
        bands = {"A": 0.04, "B": 0.05, "R": 0.06, "RE1": 0.20, "RE2": 0.45}
        expected = {
            "mSR705": (0.45 - 0.04) / (0.20 - 0.04),
            "mND705": (0.45 - 0.20) / (0.45 + 0.20 - 2.0 * 0.04),
            "VARI700": (0.20 - 1.7 * 0.06 + 0.7 * 0.05)
            / (0.20 + 2.3 * 0.06 - 1.3 * 0.05),
        }
        for name, value in expected.items():
            formula = spindex.SpectralIndices[name].formula
            self.assertAlmostEqual(eval(formula, {}, dict(bands)), value, msg=name)


if __name__ == "__main__":
    unittest.main()
