# AGENTS.md — mini-fabric プロジェクト規約

このファイルはエージェントが常に読み込むプロジェクト規約です。ここに書くのは「どのタスクでも守ること」だけにし、
個別の手順はスキル（`.agents/skills/`）、条件付きの規約はルール（`.agents/rules/`）に置きます。

## リポジトリ構成

| パス | 役割 |
| --- | --- |
| `AGENTS.md` | 常時読まれるプロジェクト規約（このファイル） |
| `.agents/rules/` | 条件付きで読まれるルール |
| `.agents/skills/<name>/SKILL.md` | スキル。入口は `dm-advisor` |
| `docs/knowledge/` | ナレッジ正本の Markdown 版（読み取り専用扱い） |
| `scripts/` | 同期・検証スクリプト |

## 基本方針

1. **ナレッジの正本は Google Drive の .docx** です。`docs/knowledge/` は `scripts/sync_knowledge.sh` で生成する写しなので、
   手で編集しないでください。内容を直す場合は Drive 側を直してから同期します。
2. **回答の根拠は `docs/knowledge/` に求めます。** 概念は `concepts/C01〜C28`、手法は `techniques/T01〜T36`、
   事例は `casebook/`、相互の関係は `Relations.md` を参照し、引用時は ID（例: `C03`, `T12`）を明記します。
3. ナレッジに根拠が見つからない場合は、推測で補わずに「ナレッジに記載なし」と明示します。
4. 迷ったらまず `dm-advisor` スキルから始め、適切な個別スキルへ振り分けます。

## スキル・ルールを編集するとき

- スキルは `.agents/skills/<name>/SKILL.md` に 1 件ずつ置き、frontmatter の `name` はディレクトリ名と一致させます。
- `name` は小文字英数字とハイフンのみ（例: `dm-quality-triage`）。
- `description` には「何をするか」と「いつ使うか」を書きます。
- 変更後は必ず `python3 scripts/validate_skills.py` を実行し、エラーがないことを確認します（CI でも同じチェックが走ります）。

## 書き方

- ドキュメント・スキル本文は日本語で書きます。識別子・ファイル名は英語。
- 秘密情報（認証情報、個人情報、Drive の共有リンクなど）をコミットしないでください。
