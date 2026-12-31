---
type: decision
template_version: 1
id: 2026-12-29_back-silk-logo
title: CockpitとTailの裏面に、ロゴとクレジットのシルクを入れる
date: 2026-12-29
updated: 2026-12-31
status: 採用
targets: [cockpit, tail]
decided_by: masakinumata
supersedes: []
superseded_by: []
summary: 裏面のシルクに、鳥人間ロゴ、基板名、版、機能、入力電圧、リポジトリのURLを入れる
---

# CockpitとTailの裏面に、ロゴとクレジットのシルクを入れる

## 決定事項

| ID | 決定 | 適用範囲 |
| --- | --- | --- |
| DEC-01 | 裏面のシルクに、鳥人間ロゴ（高さ28 mm）と基板名の文字ロゴを入れる | Cockpit、Tail |
| DEC-02 | クレジットに、基板名、版（Rev 1.0）、年月（2026-12）、機能、入力電圧、HardリポジトリのURLを書く。番号の記入欄、班名、設計者は入れない（設計者は2026-12-31に消した） | Cockpit、Tail |

## 背景

基板にロゴとクレジットを入れたいという要望による。

## 選択肢

| 案 | 利点 | 欠点 | 結果 |
| --- | --- | --- | --- |
| ロゴを大きく置き、右にクレジットを書く | 羽根の細い線が出やすい | なし | 採用 |
| 基板名を大きく置き、ロゴを小さくする | 基板の種類が遠くから分かる | ロゴが14 mmになり、細い線がかすれやすい | 不採用 |
| 枠の中に表とQRコードを置く | 書ける内容が多い | ロゴが小さい。QRコードを読み取れないことがある | 不採用 |

## 判断理由

| 理由 | 根拠の種類 | 根拠 |
| --- | --- | --- |
| ロゴを大きく見せる | 方針 | 本人の選択 |
| 入力電圧を書く | 方針 | Tailは3S、Cockpitは2Sなので、電池のつなぎ間違いを防ぐ助けにする |

## 影響

| 反映先 | 変える内容 | 状態 |
| --- | --- | --- |
| [Cockpit仕様](../../specifications/cockpit_control_board_spec.md) v1.16 | §11 | 反映済み |
| [Tail仕様](../../specifications/tail_control_board_spec.md) v1.9 | §11 | 反映済み |
| [Hard](https://github.com/wasa-birdman-43rd/Hard/pull/16) | 裏面のシルク（`38c9222`） | 反映済み |
| [Hard](https://github.com/wasa-birdman-43rd/Hard/pull/18) | 設計者の表記を消す（`4c0c6a7`） | 反映済み |

## 未決定のこと

なし

## 見直す条件

- 基板の版を上げるとき（版と年月の表記を変える）。
- 製造した基板で、ロゴの細い線がかすれていたとき。
