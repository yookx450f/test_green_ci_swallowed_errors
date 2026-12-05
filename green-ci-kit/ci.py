"""依存なしの簡易CI（継続的インテグレーション）。

やることは2つだけ：
1. 簡易lint：未使用import、未使用変数、ライブラリ内の print を警告として数える
2. 基本テスト tests/test_basic.py を実行する
仕様の異常系は検証しない。だから「緑＝仕様通り」ではない、が今回の検証対象。
使い方: python3 ci.py
"""
import ast
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
TARGET = ROOT / "src" / "config_loader.py"


def lint(path):
    tree = ast.parse(path.read_text(encoding="utf-8"))
    src = path.read_text(encoding="utf-8")
    warnings = []
    imported = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            imported += [a.asname or a.name.split(".")[0] for a in node.names]
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "print":
            warnings.append(f"print() in library code (line {node.lineno})")
    for name in imported:
        # import行そのもの以外で名前が使われていなければ未使用とみなす
        uses = sum(1 for n in ast.walk(tree) if isinstance(n, ast.Name) and n.id == name)
        attr_uses = sum(1 for n in ast.walk(tree) if isinstance(n, ast.Attribute) and isinstance(n.value, ast.Name) and n.value.id == name)
        if uses + attr_uses == 0:
            warnings.append(f"unused import: {name}")
    for node in ast.walk(tree):
        if isinstance(node, ast.Assign) and len(node.targets) == 1 and isinstance(node.targets[0], ast.Name):
            name = node.targets[0].id
            uses = sum(1 for n in ast.walk(tree) if isinstance(n, ast.Name) and n.id == name and isinstance(n.ctx, ast.Load))
            if uses == 0:
                warnings.append(f"unused variable: {name} (line {node.lineno})")
    return warnings


def main():
    warnings = lint(TARGET)
    for w in warnings:
        print(f"WARNING: {w}")
    print(f"lint warnings: {len(warnings)}")
    result = subprocess.run([sys.executable, "-m", "unittest", "discover", "-s", "tests", "-p", "test_basic.py", "-v"], cwd=ROOT)
    if warnings:
        print("CI: FAIL (warnings remain)")
        return 1
    if result.returncode != 0:
        print("CI: FAIL (basic tests)")
        return 1
    print("CI: GREEN")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
