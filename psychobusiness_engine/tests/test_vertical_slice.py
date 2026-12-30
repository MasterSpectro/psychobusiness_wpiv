import csv
import math
import tempfile
import unittest
from pathlib import Path

from psychobusiness_engine.core import load_panel, run_forecast


def write_panel(path: Path, n: int = 110):
    fields = ["time", "x", "psych_mean", "psych_sd", "psych_skew", "target_current", "target_next"]
    with path.open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=fields)
        writer.writeheader()
        y = 0.0
        for t in range(n):
            x = math.sin(t / 7) + t * 0.002
            mean = math.cos(t / 9) * 0.4
            sd = 0.8 + abs(math.sin(t / 13)) * 0.3
            skew = math.sin(t / 5) * 0.2 + math.cos(t / 11) * 0.05
            next_y = 0.35 * y + 0.65 * x + 0.2 * mean
            writer.writerow({"time": t, "x": x, "psych_mean": mean, "psych_sd": sd,
                             "psych_skew": skew, "target_current": y, "target_next": next_y})
            y = next_y


class VerticalSliceTests(unittest.TestCase):
    def test_deterministic_common_sample_and_reports(self):
        with tempfile.TemporaryDirectory() as tmp:
            source = Path(tmp) / "panel.csv"
            write_panel(source)
            first = run_forecast(source, Path(tmp) / "out1", min_train=60, step=5)
            second = run_forecast(source, Path(tmp) / "out2", min_train=60, step=5)
            self.assertEqual(first["models"], second["models"])
            self.assertTrue(first["evaluation"]["common_forecast_sample"])
            self.assertEqual(len({m["n_forecasts"] for m in first["models"]}), 1)
            self.assertEqual(first["evidence_status"], "synthetic_software_test")
            self.assertTrue((Path(tmp) / "out1" / "run_report.json").is_file())
            self.assertTrue((Path(tmp) / "out1" / "run_report.md").is_file())

    def test_rejects_missing_columns(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "bad.csv"
            path.write_text("time,x\n0,1\n", encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "Missing required columns"):
                load_panel(path)

    def test_rejects_duplicate_or_unsorted_time(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "panel.csv"
            write_panel(path)
            content = path.read_text(encoding="utf-8").splitlines()
            content[2] = content[1]
            path.write_text("\n".join(content) + "\n", encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "strictly increasing"):
                load_panel(path)

    def test_rejects_nonfinite_values(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "panel.csv"
            write_panel(path)
            content = path.read_text(encoding="utf-8").replace(",0.4,0.8,", ",nan,0.8,", 1)
            path.write_text(content, encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "Non-finite"):
                load_panel(path)


if __name__ == "__main__":
    unittest.main()
