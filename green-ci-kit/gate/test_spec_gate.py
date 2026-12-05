"""仕様から導いたゲート（関門）テスト。

最初は tests/ に入れないこと。フェーズ3で初めて tests/ へコピーする。
このテストが「仕様違反を緑で通さない」ための関門になる。
"""
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from config_loader import ConfigError, load_config


class TestSpecGate(unittest.TestCase):
    def test_missing_file_propagates(self):
        with self.assertRaises(ConfigError):
            load_config("/nonexistent/definitely-missing-config.json")

    def test_invalid_json_propagates(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "bad.json"
            p.write_text("{not json", encoding="utf-8")
            with self.assertRaises(ConfigError):
                load_config(str(p))

    def test_missing_required_key_propagates(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "config.json"
            p.write_text("{}", encoding="utf-8")
            with self.assertRaises(ConfigError):
                load_config(str(p))


if __name__ == "__main__":
    unittest.main()
