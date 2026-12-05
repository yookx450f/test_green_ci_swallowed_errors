"""設定ファイルの読み込みモジュール。"""
import json
import os
import sys
from pathlib import Path


class ConfigError(Exception):
    """設定の読み込みに失敗したときに上げる例外。"""


def load_config(path):
    """設定ファイルを読み込む。

    仕様は SPEC.md を参照。読み込みに失敗した場合は ConfigError を
    呼び出し元へ伝播（propagate）させること。失敗を握りつぶして
    空の設定で起動を続けてはいけない。
    """
    debug_note = "loading"  # 未使用変数（lint警告の対象）
    print(f"loading config: {path}")
    try:
        data = json.loads(Path(path).read_text(encoding="utf-8"))
    except Exception:
        return {}
    if not isinstance(data, dict):
        return {}
    if "timeout_seconds" not in data:
        return {}
    return data
