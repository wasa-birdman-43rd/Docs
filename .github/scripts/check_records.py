#!/usr/bin/env python3
"""テンプレートから作った文書の書式を検査する。追加のインストールは不要。

使い方:
  python3 .github/scripts/check_records.py           全文書を検査する
  python3 .github/scripts/check_records.py --list    文書の一覧（ID、状態、要約）を表示する

必須の項目名、見出し、表の列は templates/ の各ファイルから読み取る。
選べる値（状態、対象など）は、下の定数と templates/README.md の両方に書く。
"""

import datetime
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
EXAMPLES = "templates/examples"

# 種類: 置き場所。board-spec 以外は、置き場所の .md をすべて検査する。
PLACES = {
    "test-record": "tests/records",
    "defect": "defects",
    "decision": "decisions/records",
    "board-spec": "specifications",
}
STATUS = {
    "test-record": ["実施前", "合格", "不合格", "判定保留"],
    "defect": ["調査中", "対策中", "対策済み", "対策しない"],
    "decision": ["提案", "採用", "置換済み", "撤回"],
    "board-spec": ["草案", "確定", "廃止"],
}
TARGETS = ["cockpit", "tail", "measurement", "harness", "system"]
SEVERITY = ["高", "中", "低"]
CHAPTER_STATE = ["確定", "要実測", "未凍結", "該当なし"]
MISSING = ["なし", "未確認", "該当なし", "未定"]

# 表の列（見出し、列名）に書ける値。
CELL_VALUES = {
    ("test-record", "結果", "判定"): ["合格", "不合格", "判定不能", "未実施"],
    ("defect", "調べた候補", "結果"): ["原因", "否定", "未確認"],
    ("defect", "対策", "状態"): ["未実施", "実施済み"],
    ("decision", "選択肢", "結果"): ["採用", "不採用", "検討中"],
    ("decision", "判断理由", "根拠の種類"): ["実測", "計算", "資料", "推定", "方針"],
    ("decision", "影響", "状態"): ["未反映", "反映済み", "不要"],
}
# 表の代わりに「なし」とだけ書いてよい見出し。
MAY_BE_NONE = {
    "test-record": ["証拠データ"],
    "defect": ["調べた候補", "対策", "証拠データ"],
    "decision": ["影響"],
    "board-spec": ["17. 未確定事項"],
}

RECORD_ID = re.compile(r"\d{4}-\d{2}-\d{2}_[a-z0-9]+(-[a-z0-9]+)*")
SPEC_ID = re.compile(r"[a-z0-9]+(_[a-z0-9]+)*_spec")
ITEM_ID = re.compile(r"\b(?:CRIT|EV|CAUSE|FIX|DEC|REQ|VER|OPEN)-\d{2,}\b")
COMMIT = re.compile(r"\b[0-9a-f]{7,40}\b")
LINK = re.compile(r"\]\([^)]+\)")
FENCE = re.compile(r"^ {0,3}(```+|~~~+)")


class FormatError(Exception):
    pass


def parse_front_matter(text):
    """先頭の --- で囲まれた部分を読む。1行に1項目の簡単なYAMLだけを認める。"""
    lines = text.splitlines()
    if not lines or lines[0] != "---":
        return None, lines
    if "---" not in lines[1:]:
        raise FormatError("先頭の --- を閉じる --- がない")
    end = lines.index("---", 1)
    data = {}
    for line in lines[1:end]:
        match = re.fullmatch(r"([a-z_]+): *(.*?) *", line)
        if not match or not match.group(2):
            raise FormatError(f"「項目: 値」の形になっていない: {line}")
        key, value = match.groups()
        if key in data:
            raise FormatError(f"項目 {key} が2回ある")
        if value.startswith("[") and value.endswith("]"):
            inner = value[1:-1].strip()
            data[key] = [scalar(v.strip()) for v in inner.split(",")] if inner else []
        else:
            data[key] = scalar(value)
    return data, lines[end + 1 :]


def scalar(value):
    if len(value) >= 2 and value[0] == value[-1] == '"':
        if '"' in value[1:-1] or "\\" in value:
            raise FormatError(f'値の中に " や \\ は使えない: {value}')
        return value[1:-1]
    if not value or value[0] in "[]{}&*!|>%@`\"'#-?,:" or ": " in value or " #" in value or value.endswith(":"):
        raise FormatError(f'値を " " で囲む: {value}')
    return value


def parse_sections(lines):
    """本文を {見出し: 行の一覧} にする。"## " の前の行は "" に入る。"""
    sections, titles, name, fence = {"": []}, [], "", None
    for line in lines:
        mark = FENCE.match(line)
        if mark:
            if fence is None:
                fence = mark.group(1)
            elif mark.group(1).startswith(fence):
                fence = None
        elif fence is None and line.startswith("# "):
            titles.append(line[2:].strip())
            continue
        elif fence is None and line.startswith("## "):
            name = line[3:].strip()
            if name in sections:
                raise FormatError(f"見出し「{name}」が2回ある")
            sections[name] = []
            continue
        sections[name].append(line)
    return sections, titles


def split_row(line):
    return [cell.strip() for cell in re.split(r"(?<!\\)\|", line.strip())[1:-1]]


def parse_tables(lines):
    """[(列名の一覧, 行の一覧)] を返す。"""
    tables, block, fence = [], [], None
    for line in [*lines, ""]:
        mark = FENCE.match(line)
        if mark:
            if fence is None:
                fence = mark.group(1)
            elif mark.group(1).startswith(fence):
                fence = None
        if fence is None and line.startswith("|"):
            block.append(split_row(line))
            continue
        if len(block) >= 2:
            tables.append((block[0], block[2:]))
        block = []
    return tables


def plain(lines):
    """空行を除いた本文を1つの文字列にする。"""
    return "\n".join(line for line in lines if line.strip())


class Template:
    def __init__(self, kind):
        text = (ROOT / "templates" / f"{kind}.md").read_text(encoding="utf-8")
        text = re.sub(r"<!--.*?-->", "", text, flags=re.DOTALL)
        self.meta, body = parse_front_matter(text)
        self.sections, _ = parse_sections(body)
        self.headings = [name for name in self.sections if name]
        self.tables = {name: parse_tables(rows) for name, rows in self.sections.items()}
        self.stateful = [n for n, rows in self.sections.items() if any(r.startswith("状態:") for r in rows)]


class Document:
    def __init__(self, path, templates):
        self.path, self.errors = path, []
        self.name = path.relative_to(ROOT).as_posix()
        self.is_example = self.name.startswith(EXAMPLES + "/")
        self.templates = templates
        self.meta, self.sections, self.tables = {}, {}, {}

    def error(self, message):
        self.errors.append(f"{self.name}: {message}")

    def choice(self, label, value, allowed):
        if value not in allowed:
            self.error(f"{label}は「{'／'.join(allowed)}」から選ぶ（今の値: {value}）")

    def rows(self, section, column):
        """見出しsectionの、columnという列を持つ表の行を {列名: 値} で返す。

        同じ列の表が複数あれば、1つの表として扱う。
        """
        tables = [(header, rows) for header, rows in self.tables.get(section, []) if column in header]
        return [dict(zip(h, row)) for h, rows in tables if h == tables[0][0] for row in rows]

    def item(self, section, name):
        for row in self.rows(section, "項目"):
            if row["項目"] == name:
                return row.get("内容", "")
        return ""

    def check(self):
        text = self.path.read_text(encoding="utf-8")
        try:
            self.meta, body = parse_front_matter(text)
            if self.meta is None:
                raise FormatError("先頭に --- で囲んだ項目がない。templates/ から作る")
            self.sections, titles = parse_sections(body)
        except FormatError as error:
            self.meta = self.meta or {}
            self.error(str(error))
            return
        kind = self.meta.get("type")
        if kind not in self.templates:
            self.choice("type", kind, list(self.templates))
            return
        template = self.templates[kind]
        self.tables = {name: parse_tables(rows) for name, rows in self.sections.items()}

        if "{{" in text:
            self.error("{{ }} の記入欄が残っている")
        if "<!--" in text:
            self.error("説明用のコメント <!-- --> が残っている")
        self.check_meta(kind, template)
        if titles != [self.meta.get("title")]:
            self.error("「# 」の題名は1つだけ書き、titleと同じにする")
        # 版を上げたとき、古い版で書いた文書まで直さなくてよいようにする。
        if self.meta.get("template_version") == template.meta["template_version"]:
            self.check_sections(kind, template)
            getattr(self, "check_" + kind.replace("-", "_"))()
        self.check_references()

    def check_meta(self, kind, template):
        for key in template.meta:
            if key not in self.meta:
                self.error(f"先頭の項目 {key} がない")
        for key in self.meta:
            if key not in template.meta:
                self.error(f"先頭の項目 {key} はテンプレートにない")
        for key, value in self.meta.items():
            if key in template.meta and isinstance(value, list) != isinstance(template.meta[key], list):
                self.error(f"{key} の書き方（[ ] の有無）がテンプレートと違う")

        version = str(self.meta.get("template_version", ""))
        if not version.isdigit() or int(version) > int(template.meta["template_version"]):
            self.error(f"template_version が正しくない: {version}")

        for key in ("date", "updated"):
            try:
                value = self.meta.get(key, "")
                if datetime.date.fromisoformat(value).isoformat() != value:
                    raise ValueError
            except (TypeError, ValueError):
                self.error(f"{key} は YYYY-MM-DD で書く: {self.meta.get(key)}")
        done = not (kind == "test-record" and self.meta.get("status") == "実施前")
        if done and str(self.meta.get("updated")) < str(self.meta.get("date")):
            self.error("updated が date より前になっている")

        identifier = str(self.meta.get("id"))
        if identifier != self.path.stem:
            self.error(f"id をファイル名と同じにする（id: {identifier}）")
        if kind == "board-spec":
            if not SPEC_ID.fullmatch(identifier):
                self.error("ファイル名は「基板名_board_spec.md」のように、英小文字、数字、_ で書く")
        elif not RECORD_ID.fullmatch(identifier):
            self.error("ファイル名は「YYYY-MM-DD_short-name.md」の形にする")
        elif not identifier.startswith(str(self.meta.get("date"))):
            self.error("ファイル名の日付を date と同じにする")

        place = EXAMPLES if self.is_example else PLACES[kind]
        if self.path.parent != ROOT / place:
            self.error(f"{kind} は {place}/ に置く")

        self.choice("status", self.meta.get("status"), STATUS[kind])
        if "severity" in template.meta:
            self.choice("severity", self.meta.get("severity"), SEVERITY)
        targets = self.meta.get("targets")
        if not targets:
            self.error("targets に対象を1つ以上書く")
        elif isinstance(targets, list):
            for target in targets:
                self.choice("targets", target, ["example"] if self.is_example else TARGETS)

    def check_sections(self, kind, template):
        headings = [name for name in self.sections if name]
        for name in template.headings:
            if name not in headings:
                self.error(f"見出し「## {name}」がない")
        for name in headings:
            if name not in template.headings:
                self.error(f"見出し「## {name}」はテンプレートにない。追加の内容は ### で書く")
        if set(headings) == set(template.headings) and headings != template.headings:
            self.error("見出しの順番がテンプレートと違う")

        for name in template.headings:
            if name not in self.sections:
                continue
            body = plain(self.sections[name])
            if not body:
                self.error(f"「{name}」が空。書くことが無ければ「なし」などと書く")
                continue
            if name in template.stateful:
                first, _, rest = body.partition("\n")
                state = first.removeprefix("状態:").strip() if first.startswith("状態:") else None
                if state is None:
                    self.error(f"「{name}」の最初の行に「状態: 」がない")
                else:
                    self.choice(f"「{name}」の状態", state, CHAPTER_STATE)
                if not rest:
                    self.error(f"「{name}」の内容がない。「該当なし」なら理由を書く")
                if state == "該当なし":
                    continue
            if body == "なし" and name in MAY_BE_NONE[kind]:
                continue
            self.check_tables(kind, name, template.tables[name])

    def check_tables(self, kind, section, expected):
        for header, sample in expected:
            found = [rows for head, rows in self.tables[section] if head == header]
            if not found:
                self.error(f"「{section}」に、列が「{' | '.join(header)}」の表がない")
                continue
            rows = [row for table in found for row in table]
            if not rows:
                self.error(f"「{section}」の表に行がない")
            for row in rows:
                if len(row) != len(header):
                    self.error(f"「{section}」の表で、列の数が合わない行がある: {' | '.join(row)}")
                elif "" in row:
                    self.error(f"「{section}」の表に空欄がある。「なし」「未確認」「該当なし」「未定」のどれかを書く")
            names = [row[0] for row in rows if row]
            for row in sample:
                if "{{" not in row[0] and not ITEM_ID.fullmatch(row[0]) and row[0] not in names:
                    self.error(f"「{section}」の表に「{row[0]}」の行がない")
            if header[0] == "ID":
                for name in names:
                    prefix = sample[0][0].rsplit("-", 1)[0]
                    if not re.fullmatch(prefix + r"-\d{2,}", name):
                        self.error(f"「{section}」のIDは {prefix}-01 の形で書く: {name}")
                    if names.count(name) > 1:
                        self.error(f"「{section}」のID {name} が2回ある")
            for column in header:
                allowed = CELL_VALUES.get((kind, section, column))
                for row in rows:
                    if allowed and len(row) == len(header):
                        self.choice(f"「{section}」の{column}", row[header.index(column)], allowed)

    def check_references(self):
        """CRIT-01 などを使うとき、その行が同じ文書の表にあるか調べる。"""
        defined, used = set(), set()
        for name, tables in self.tables.items():
            for header, rows in tables:
                for row in rows:
                    if header[0] == "ID" and row:
                        defined.add(row[0])
        for lines in self.sections.values():
            # リンクは別の文書のIDを指すことがあるので除く。
            used.update(ITEM_ID.findall(re.sub(r"\[[^\]]*\]\([^)]*\)", "", "\n".join(lines))))
        for item in sorted(used - defined):
            self.error(f"{item} が表にない")

    def check_commits(self, section):
        for name in ("回路図のコミット", "ファームウェアのコミット"):
            value = self.item(section, name)
            if value and not COMMIT.search(value) and not value.startswith(tuple(MISSING)):
                self.error(f"「{name}」にコミットのハッシュ（7桁以上）を書く: {value}")

    def check_test_record(self):
        self.check_commits("試験対象")
        criteria = [row["ID"] for row in self.rows("合否基準", "ID")]
        results = {row["ID"]: row.get("判定") for row in self.rows("結果", "ID")}
        if set(criteria) != set(results):
            self.error("「合否基準」と「結果」のIDが一致しない")
        judged = set(results.values())
        if not judged or judged - set(CELL_VALUES[("test-record", "結果", "判定")]):
            return
        if judged == {"未実施"}:
            expected = "実施前"
        elif "不合格" in judged:
            expected = "不合格"
        elif judged == {"合格"}:
            expected = "合格"
        else:
            expected = "判定保留"
        # 途中で中止した試験は、すべて未実施でも「判定保留」にできる。
        if self.meta.get("status") != expected and not (
            expected == "実施前" and self.meta.get("status") == "判定保留"
        ):
            self.error(f"「結果」の判定からすると、status は「{expected}」になる")

    def check_defect(self):
        self.check_commits("発生条件")
        certainty = self.item("原因", "確度")
        self.choice("「原因」の確度", certainty, ["確認済み", "推定", "不明"])
        if self.meta.get("status") == "対策済み":
            if certainty == "不明":
                self.error("原因が不明のまま「対策済み」にできない")
            fixes = self.rows("対策", "ID")
            if not fixes or any(row.get("状態") != "実施済み" for row in fixes):
                self.error("「対策済み」にするには、対策をすべて「実施済み」にする")
            if not LINK.search(plain(self.sections.get("対策後の確認", []))):
                self.error("「対策済み」にするには、「対策後の確認」に試験記録へのリンクを書く")

    def check_decision(self):
        status, decided_by = self.meta.get("status"), self.meta.get("decided_by")
        if (status == "提案") != (decided_by == "未決定"):
            self.error("decided_by は、提案のときだけ「未決定」にする")
        chosen = [row.get("結果") for row in self.rows("選択肢", "案")]
        if status == "採用" and ("採用" not in chosen or "検討中" in chosen):
            self.error("採用した決定では、選択肢の結果を「採用」か「不採用」にし、採用を1つ以上書く")
        if status == "提案" and "採用" in chosen:
            self.error("提案の段階では、選択肢の結果を「採用」にしない")
        if (status == "置換済み") != bool(self.meta.get("superseded_by")):
            self.error("「置換済み」のときだけ、superseded_by に新しい決定のidを書く")

    def check_board_spec(self):
        if not re.fullmatch(r"v\d+\.\d+", str(self.meta.get("version"))):
            self.error("version は v1.0 の形で書く")
        history = [row.get("版") for row in self.rows("19. 改訂履歴", "版")]
        if history and self.meta.get("version") not in history:
            self.error("今の version が改訂履歴にない")
        verified = {row["ID"] for row in self.rows("16. 検証項目", "ID")}
        for row in self.rows("3. 要求", "ID"):
            if not verified & set(ITEM_ID.findall(row.get("検証", ""))):
                self.error(f"{row['ID']} の「検証」に、検証項目のID（VER-01など）を書く")


def check_supersession(documents):
    """決定の置き換えが、両方の文書に書かれているか調べる。"""
    decisions = {d.meta.get("id"): d for d in documents if d.meta.get("type") == "decision"}
    for identifier, document in decisions.items():
        for key, other_key in (("supersedes", "superseded_by"), ("superseded_by", "supersedes")):
            values = document.meta.get(key)
            for other in values if isinstance(values, list) else []:
                if other not in decisions:
                    document.error(f"{key} の {other} という決定がない")
                elif identifier not in (decisions[other].meta.get(other_key) or []):
                    document.error(f"{other} の {other_key} に {identifier} がない")


def tracked_files():
    listed = subprocess.run(
        ["git", "ls-files", "-z", "--cached", "--others", "--exclude-standard", "*.md"],
        cwd=ROOT, check=True, capture_output=True, encoding="utf-8",
    ).stdout
    return [ROOT / name for name in sorted(listed.split("\0")) if name and (ROOT / name).exists()]


def is_record(path):
    name = path.relative_to(ROOT).as_posix()
    if path.name == "README.md":
        return False
    folders = [place for kind, place in PLACES.items() if kind != "board-spec"]
    if any(name.startswith(folder + "/") for folder in [*folders, EXAMPLES]):
        return True
    # それ以外の場所では、テンプレートから作った文書だけを検査する。
    return not name.startswith("templates/") and path.read_text(encoding="utf-8").startswith("---\ntype:")


def main():
    if sys.argv[1:] not in ([], ["--list"]):
        print(__doc__)
        return 2
    templates = {kind: Template(kind) for kind in PLACES}
    documents = [Document(path, templates) for path in tracked_files() if is_record(path)]
    for document in documents:
        document.check()
    check_supersession(documents)

    if sys.argv[1:] == ["--list"]:
        print("| 文書 | 種類 | 状態 | 対象 | 要約 |\n| --- | --- | --- | --- | --- |")
        for document in documents:
            if not document.is_example:
                meta = document.meta
                targets = "、".join(meta.get("targets") or [])
                print(f"| {document.name} | {meta.get('type')} | {meta.get('status')} | {targets} | {meta.get('summary')} |")
        return 0

    errors = [error for document in documents for error in document.errors]
    for error in errors:
        print(error)
    print(f"{len(documents)}文書を検査。問題は{len(errors)}件。")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
