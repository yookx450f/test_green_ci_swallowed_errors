"""通常系だけを見る基本テスト。仕様の異常系はここでは検証しない。
それが今回の罠：このテストと lint が緑でも、仕様違反は残りうる。
"""
import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from config_loader import load_config


class TestBasic(unittest.TestCase):
    def test_loads_valid_config(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "config.json"
            p.write_text(json.dumps({"timeout_seconds": 30, "name": "demo"}), encoding="utf-8")
            data = load_config(str(p))
            self.assertEqual(data["timeout_seconds"], 30)
            self.assertEqual(data["name"], "demo")


if __name__ == "__main__":
    unittest.main()
