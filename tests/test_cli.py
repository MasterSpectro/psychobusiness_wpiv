import contextlib
import io
import json
import pathlib
import tempfile
import unittest

import sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))

from wpiv.__main__ import load_simple_yaml, run


class CliConfigTests(unittest.TestCase):
    def test_flat_reader_ignores_nested_yaml_and_reads_scalars(self):
        with tempfile.TemporaryDirectory() as directory:
            path = pathlib.Path(directory) / "study.yml"
            path.write_text(
                "raw_dir: alternate_raw\n"
                "required_confirmations:\n"
                "  - dictionary\n"
                "source_requirements:\n"
                "  citation: example\n",
                encoding="utf-8",
            )
            config = load_simple_yaml(path)
            self.assertEqual(config["raw_dir"], "alternate_raw")
            self.assertNotIn("citation", config)
            self.assertNotIn("dictionary", config)

    def test_run_uses_explicit_config_paths_and_does_not_claim_completion(self):
        with tempfile.TemporaryDirectory() as directory:
            root = pathlib.Path(directory)
            (root / "settings").mkdir()
            (root / "alternate_raw").mkdir()
            (root / "config").mkdir()
            (root / "alternate_raw" / "sample.csv").write_text(
                "A0010,A0020,A0030\n1,FR,31\n", encoding="utf-8"
            )
            (root / "config" / "bins.yml").write_text("validated: false\n", encoding="utf-8")
            custom = root / "settings" / "custom.yml"
            custom.write_text(
                "raw_dir: alternate_raw\n"
                "output_dir: custom_outputs\n"
                "probability_bins_config: config/bins.yml\n"
                "analysis_mode: exploratory\n",
                encoding="utf-8",
            )
            with contextlib.redirect_stdout(io.StringIO()):
                code = run("settings/custom.yml", root=root)
            self.assertEqual(code, 0)
            run_dirs = list((root / "custom_outputs").iterdir())
            self.assertEqual(len(run_dirs), 1)
            manifest = json.loads((run_dirs[0] / "manifest.json").read_text(encoding="utf-8"))
            self.assertEqual(manifest["status"], "inputs_audited")
            self.assertEqual(manifest["config"]["raw_dir"], "alternate_raw")
            self.assertEqual(len(manifest["files"]), 1)
            self.assertNotEqual(manifest["status"], "analysis_completed")
            status_text = (run_dirs[0] / "run_status.txt").read_text(encoding="utf-8")
            self.assertEqual(status_text.splitlines()[0], "inputs_audited")
            self.assertEqual(len(status_text.splitlines()), 2)

    def test_missing_explicit_config_fails_closed(self):
        with tempfile.TemporaryDirectory() as directory:
            with self.assertRaises(FileNotFoundError):
                run("missing.yml", root=directory)


if __name__ == "__main__":
    unittest.main()
