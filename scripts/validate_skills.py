#!/usr/bin/env python3
"""SKILL.md と rules の形式チェック。

チェック内容:
  skills (.agents/skills/<dir>/SKILL.md)
    - SKILL.md が存在する
    - frontmatter があり、name と description を持つ
    - name がディレクトリ名と一致し、小文字英数字とハイフンのみ（64 文字以内）
    - description が空でなく 1024 文字以内
    - 本文が空でない
    - 本文中の相対リンクが実在するファイルを指す
  rules (.agents/rules/*.md)
    - frontmatter があり、description と trigger を持つ
    - trigger が always_on / model_decision / glob / manual のいずれか
    - trigger が glob のとき globs が空でない

使い方: python3 scripts/validate_skills.py [repo_root]
エラーがあれば終了コード 1。外部ライブラリには依存しない。
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

NAME_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
LINK_RE = re.compile(r"\[[^\]]*\]\(([^)\s]+)\)")
VALID_TRIGGERS = {"always_on", "model_decision", "glob", "manual"}


def parse_frontmatter(text: str) -> tuple[dict[str, object] | None, str]:
    """先頭の --- で囲まれた簡易 YAML（key: value、[a, b] 形式のリスト）を読む。"""
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return None, text
    for i in range(1, len(lines)):
        if lines[i].strip() == "---":
            fm: dict[str, object] = {}
            for raw in lines[1:i]:
                if not raw.strip() or raw.lstrip().startswith("#"):
                    continue
                if ":" not in raw:
                    raise ValueError(f"frontmatter の行を解釈できません: {raw!r}")
                key, _, value = raw.partition(":")
                value = value.strip()
                if value.startswith("[") and value.endswith("]"):
                    inner = value[1:-1].strip()
                    fm[key.strip()] = [v.strip().strip("'\"") for v in inner.split(",")] if inner else []
                else:
                    fm[key.strip()] = value.strip("'\"")
            return fm, "\n".join(lines[i + 1 :])
    raise ValueError("frontmatter の終端 --- がありません")


def check_links(path: Path, body: str, errors: list[str]) -> None:
    for target in LINK_RE.findall(body):
        if re.match(r"^[a-z]+:", target) or target.startswith("#"):
            continue
        file_part = target.split("#", 1)[0]
        if file_part and not (path.parent / file_part).exists():
            errors.append(f"{path}: リンク先が存在しません: {target}")


def validate_skills(root: Path, errors: list[str]) -> int:
    skills_dir = root / ".agents" / "skills"
    if not skills_dir.is_dir():
        errors.append(f"{skills_dir}: ディレクトリがありません")
        return 0
    count = 0
    for d in sorted(p for p in skills_dir.iterdir() if p.is_dir()):
        skill = d / "SKILL.md"
        if not skill.is_file():
            errors.append(f"{d}: SKILL.md がありません")
            continue
        count += 1
        try:
            fm, body = parse_frontmatter(skill.read_text(encoding="utf-8"))
        except ValueError as e:
            errors.append(f"{skill}: {e}")
            continue
        if fm is None:
            errors.append(f"{skill}: frontmatter がありません")
            continue
        name = fm.get("name")
        desc = fm.get("description")
        if not isinstance(name, str) or not name:
            errors.append(f"{skill}: name がありません")
        else:
            if name != d.name:
                errors.append(f"{skill}: name '{name}' がディレクトリ名 '{d.name}' と一致しません")
            if not NAME_RE.match(name) or len(name) > 64:
                errors.append(f"{skill}: name '{name}' は小文字英数字とハイフンのみ・64 文字以内にしてください")
        if not isinstance(desc, str) or not desc:
            errors.append(f"{skill}: description がありません")
        elif len(desc) > 1024:
            errors.append(f"{skill}: description が 1024 文字を超えています（{len(desc)} 文字）")
        if not body.strip():
            errors.append(f"{skill}: 本文が空です")
        check_links(skill, body, errors)
    return count


def validate_rules(root: Path, errors: list[str]) -> int:
    rules_dir = root / ".agents" / "rules"
    if not rules_dir.is_dir():
        return 0
    count = 0
    for rule in sorted(rules_dir.glob("*.md")):
        count += 1
        try:
            fm, body = parse_frontmatter(rule.read_text(encoding="utf-8"))
        except ValueError as e:
            errors.append(f"{rule}: {e}")
            continue
        if fm is None:
            errors.append(f"{rule}: frontmatter がありません")
            continue
        if not fm.get("description"):
            errors.append(f"{rule}: description がありません")
        trigger = fm.get("trigger")
        if trigger not in VALID_TRIGGERS:
            errors.append(f"{rule}: trigger は {sorted(VALID_TRIGGERS)} のいずれかにしてください（現在: {trigger!r}）")
        if trigger == "glob" and not fm.get("globs"):
            errors.append(f"{rule}: trigger が glob のときは globs を指定してください")
        if not body.strip():
            errors.append(f"{rule}: 本文が空です")
        check_links(rule, body, errors)
    return count


def main() -> int:
    root = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parent.parent
    errors: list[str] = []
    n_skills = validate_skills(root, errors)
    n_rules = validate_rules(root, errors)
    for e in errors:
        print(f"ERROR {e}")
    print(f"skills: {n_skills} 件, rules: {n_rules} 件, エラー: {len(errors)} 件")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
