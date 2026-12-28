---
type: decision
template_version: 1
id: 2026-12-12_can-tvs-esd2can24
title: CAN用TVSの基準品をESD2CAN24DBZRQ1にする
date: 2026-12-12
updated: 2026-12-23
status: 採用
targets: [cockpit, tail, measurement]
decided_by: masakinumata
supersedes: [2026-11-30_can-tvs-esd2canfd24]
superseded_by: []
summary: CAN用TVSの基準品はESD2CAN24DBZRQ1、第一代替はESD2CANFD24DBZRQ1とする
---

# CAN用TVSの基準品をESD2CAN24DBZRQ1にする

## 決定事項

| ID | 決定 | 適用範囲 |
| --- | --- | --- |
| DEC-01 | CAN TVSはESD2CAN24DBZRQ1を設計基準品とする。従来のESD2CANFD24DBZRQ1は第一代替候補。500 kbpsでは小さな容量差よりサージ耐量を重視。汎用SOT-23の共通ランドとピン配置を用いて調達難に備える。代替時はランドと保護性能を確認し、実装在庫と販売店在庫を混同しない。DigiKeyの最新在庫は未確認。 | 全基板。初回発注は、在庫のため第一代替を実装（[2026-12-18](2026-12-18_jlc-common-parts.md)） |

## 背景

判断ログの「2026-12-12 — LEDの昼夜視認性・バッファ・CAN TVSの更新」から移した。

## 選択肢

| 案 | 利点 | 欠点 | 結果 |
| --- | --- | --- | --- |
| ESD2CAN24DBZRQ1 | サージ耐量が大きい | 容量が少し大きい | 採用 |
| ESD2CANFD24DBZRQ1 | 容量が小さい | サージ耐量が小さい | 不採用 |

## 判断理由

| 理由 | 根拠の種類 | 根拠 |
| --- | --- | --- |
| 500 kbpsでは、小さな容量差よりサージ耐量を重視する。 | 方針 | なし |

## 影響

| 反映先 | 変える内容 | 状態 |
| --- | --- | --- |
| Tail仕様 §7 | 決定の内容を書く | 反映済み |
| 操舵CAN共通仕様 | 基準品と代替を書く | 反映済み |

## 未決定のこと

TVSの入手性、代替適合、過渡保護の確認。

## 見直す条件

なし
