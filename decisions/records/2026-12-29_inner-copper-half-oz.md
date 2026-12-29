---
type: decision
template_version: 1
id: 2026-12-29_inner-copper-half-oz
title: CockpitとTailの内層の銅箔を0.5 ozとする
date: 2026-12-29
updated: 2026-12-29
status: 採用
targets: [cockpit, tail]
decided_by: masakinumata
supersedes: []
superseded_by: []
summary: CockpitとTailの銅箔は外層1 oz、内層0.5 ozとする。仕様書の「内層とも1 oz」を改める
---

# CockpitとTailの内層の銅箔を0.5 ozとする

## 決定事項

| ID | 決定 | 適用範囲 |
| --- | --- | --- |
| DEC-01 | 銅箔は、外層（L1・L4）を1 oz、内層（L2・L3）を0.5 ozとする | Cockpit、Tail |

## 背景

仕様書には「外層・内層とも1 oz」と書いてあったが、発注は内層0.5 ozの予定だった。発注の前に仕様書を合わせる。[2026-09-30のDEC-02](2026-09-30_tail-pcb-stackup.md)（銅厚1 oz）のうち、内層だけを改める。4層と取付穴の決定は変えない。

## 選択肢

| 案 | 利点 | 欠点 | 結果 |
| --- | --- | --- | --- |
| 内層0.5 oz | JLCPCBの標準の内層で、追加の指定が要らない | GNDと電源の内層の抵抗が、1 ozの約2倍になる | 採用 |
| 内層1 oz | 内層の抵抗が小さい | 標準ではないので、追加の指定が要る | 不採用 |

## 判断理由

| 理由 | 根拠の種類 | 根拠 |
| --- | --- | --- |
| 0.5 ozでも電圧降下が小さい | 計算 | [操舵基板の解析](../../specifications/steering_board_analysis.md) は内層17.5 µm（0.5 oz）で計算した。サーボ2台に3.9 AずつでTailのGNDの電位差は6.0 mV |
| 標準の内層が0.5 oz | 資料 | [JLCPCBの製造仕様](https://jlcpcb.com/capabilities/pcb-capabilities)（2026-12-29に確認） |

## 影響

| 反映先 | 変える内容 | 状態 |
| --- | --- | --- |
| [Cockpit仕様](../../specifications/cockpit_control_board_spec.md) v1.12 | §11の層構成 | 反映済み |
| [Tail仕様](../../specifications/tail_control_board_spec.md) v1.6 | §11の層構成 | 反映済み |
| Hard | KiCadの積層設定の内層の銅厚（35 µmになっている）。銅箔の形は変わらない | 未反映 |

## 未決定のこと

なし

## 見直す条件

試作で、内層を通る電流の電圧降下か温度上昇が、計算より大きかったとき。
