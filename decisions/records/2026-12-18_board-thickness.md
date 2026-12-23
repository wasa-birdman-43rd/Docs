---
type: decision
template_version: 1
id: 2026-12-18_board-thickness
title: CockpitとTailの基板厚を1.6 mmとする
date: 2026-12-18
updated: 2026-12-23
status: 採用
targets: [cockpit, tail]
decided_by: masakinumata
supersedes: [2026-09-30_tail-board-thickness]
superseded_by: []
summary: 基板厚はCockpit、Tailとも1.6 mm。2026-09-30の1.2 mmを置き換える
---

# CockpitとTailの基板厚を1.6 mmとする

## 決定事項

| ID | 決定 | 適用範囲 |
| --- | --- | --- |
| DEC-01 | 基板厚は1.6 mmとする（Tail・Cockpitとも）。2026-09-30の1.2 mm決定を置き換える。TailのPCB作業図は既に1.6 mm（4層、外層・内層とも1 oz、コア1.24 mm）。 | Cockpit、Tail |

## 背景

判断ログの「2026-12-18 — 基板厚・CANコネクタ形状・Cockpit構成の決定」から移した。本人決定。Tailの回路図・PCB（[Hard `feature/Tail` 59cfcb4](https://github.com/wasa-birdman-43rd/Hard/tree/59cfcb4f35caf52019e802b4fc9dfea30e7f48dc)）を照合した結果を受けて決めた。

## 選択肢

| 案 | 利点 | 欠点 | 結果 |
| --- | --- | --- | --- |
| 1.6 mm | TailのPCB作業図と一致する | 未確認（当時の記録に無い） | 採用 |

## 判断理由

| 理由 | 根拠の種類 | 根拠 |
| --- | --- | --- |
| TailのPCB作業図が既に1.6 mmになっている。 | 資料 | Hard `feature/Tail` `59cfcb4` |

## 影響

| 反映先 | 変える内容 | 状態 |
| --- | --- | --- |
| Tail仕様 §11 | 決定の内容を書く | 反映済み |
| Cockpit仕様 §11 | 板厚を書く | 反映済み |

## 未決定のこと

なし

## 見直す条件

なし
