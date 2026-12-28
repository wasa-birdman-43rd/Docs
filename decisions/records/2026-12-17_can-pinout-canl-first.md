---
type: decision
template_version: 1
id: 2026-12-17_can-pinout-canl-first
title: CANコネクタの1番をCANL、2番をCANHとする
date: 2026-12-17
updated: 2026-12-23
status: 採用
targets: [cockpit, tail, measurement]
decided_by: masakinumata
supersedes: [2026-10-12_can-pinout-canh-first]
superseded_by: []
summary: CANコネクタの配列は1番CANL、2番CANH、3番GND、4番NC。Tailの基板に合わせて入れ替えた
---

# CANコネクタの1番をCANL、2番をCANHとする

## 決定事項

| ID | 決定 | 適用範囲 |
| --- | --- | --- |
| DEC-01 | CANコネクタの1番をCANL、2番をCANH、3番をGND、4番をNCとする。 | 全基板 |
| DEC-02 | [共通仕様](../../specifications/steering_can_interface.md)に従い、コックピットと計測基板も同じ配列で設計する。旧基板や既存ハーネスを使う場合は、通電前に両端の信号名を照合し、CANH同士、CANL同士の導通を確認する。 | Cockpit、計測基板、旧ハーネス |

## 背景

判断ログの「2026-12-17 — 操舵CANコネクタの1番と2番を入れ替え」から移した。[テール基板のPCB](https://github.com/wasa-birdman-43rd/Hard/blob/feature/Tail/Tail/Tail.kicad_pcb)でJ101の1番がCANL、2番がCANHであることを確認。旧仕様は1番がCANH、2番がCANL。3番GND、4番NCは変更なし。

## 選択肢

| 案 | 利点 | 欠点 | 結果 |
| --- | --- | --- | --- |
| 1番CANL、2番CANH | Tailの基板と一致する | 旧基板や既存ハーネスと配列が違う | 採用 |
| 1番CANH、2番CANL（旧仕様） | 既存ハーネスと一致する | Tailの基板と一致しない | 不採用 |

## 判断理由

| 理由 | 根拠の種類 | 根拠 |
| --- | --- | --- |
| TailのPCBのJ101が、1番CANL、2番CANHになっている。 | 資料 | Hard `feature/Tail` のTail.kicad_pcb |

## 影響

| 反映先 | 変える内容 | 状態 |
| --- | --- | --- |
| Tail仕様 §7、§10 | 決定の内容を書く | 反映済み |
| Cockpit仕様 §7、§10 | 配列を書く | 反映済み |
| 操舵CAN共通仕様 | 配列を書く | 反映済み |

## 未決定のこと

なし

## 見直す条件

なし
