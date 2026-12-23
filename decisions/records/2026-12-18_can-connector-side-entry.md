---
type: decision
template_version: 1
id: 2026-12-18_can-connector-side-entry
title: CANコネクタを横型のS04B-XASK-1とする
date: 2026-12-18
updated: 2026-12-23
status: 採用
targets: [cockpit, tail]
decided_by: masakinumata
supersedes: []
superseded_by: []
summary: CANコネクタはCockpit、Tailとも横型のJST S04B-XASK-1とする
---

# CANコネクタを横型のS04B-XASK-1とする

## 決定事項

| ID | 決定 | 適用範囲 |
| --- | --- | --- |
| DEC-01 | CANコネクタは横型（サイドエントリ）JST S04B-XASK-1とする（Tail・Cockpitとも）。TailのPCB作業図のJ101は横型フットプリントで、[手実装品リスト](https://github.com/wasa-birdman-43rd/Hard/blob/59cfcb4f35caf52019e802b4fc9dfea30e7f48dc/Tail/review/2026-12-15/manual_purchase.csv)の縦型B04B-XASK-1の記載とは異なる。購入時は横型のS04B-XASK-1(LF)(SN)を選ぶ。ピン配列（1=CANL、2=CANH、3=GND、4=NC）は変更なし。 | Cockpit、Tail |

## 背景

判断ログの「2026-12-18 — 基板厚・CANコネクタ形状・Cockpit構成の決定」から移した。Tailの回路図とPCB（`59cfcb4`）を照合した結果を受けて決めた。

## 選択肢

| 案 | 利点 | 欠点 | 結果 |
| --- | --- | --- | --- |
| 横型 S04B-XASK-1 | PCBのフットプリントと一致する | 未確認（当時の記録に無い） | 採用 |
| 縦型 B04B-XASK-1 | 未確認（当時の記録に無い） | PCBのフットプリントと合わない | 不採用 |

## 判断理由

| 理由 | 根拠の種類 | 根拠 |
| --- | --- | --- |
| TailのPCB作業図のJ101が横型フットプリントである。 | 資料 | Hard `feature/Tail` `59cfcb4` |

## 影響

| 反映先 | 変える内容 | 状態 |
| --- | --- | --- |
| Tail仕様 §7、§10 | 決定の内容を書く | 反映済み |
| Cockpit仕様 §7、§10 | 品番を書く | 反映済み |
| Tailの手実装品リスト | B04BをS04Bに直す | 未反映 |

## 未決定のこと

なし

## 見直す条件

なし
