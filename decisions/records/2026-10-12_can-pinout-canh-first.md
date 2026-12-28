---
type: decision
template_version: 1
id: 2026-10-12_can-pinout-canh-first
title: CANコネクタの1番をCANH、2番をCANLとする
date: 2026-10-12
updated: 2026-12-23
status: 置換済み
targets: [cockpit, tail, measurement]
decided_by: masakinumata
supersedes: []
superseded_by: [2026-12-17_can-pinout-canl-first]
summary: CANコネクタの1番をCANH、2番をCANLとした。2026-12-17に入れ替え
---

# CANコネクタの1番をCANH、2番をCANLとする

## 決定事項

| ID | 決定 | 適用範囲 |
| --- | --- | --- |
| DEC-01 | CANはJST XA 4極、1=CANH、2=CANL、3=GND、4=NC。NCそのものが機械キーになるのではなく、4極ハウジングと他の3極の形状差で誤挿入を防ぐ。 | 全基板のCANコネクタ |

### 置き換えた決定

この決定は、次の決定に置き換わった。

- [CANコネクタの1番をCANL、2番をCANHとする](2026-12-17_can-pinout-canl-first.md)

## 背景

判断ログの「2026-10-05〜2026-10-12 — コックピット設計・整合性レビュー・BBM」から移した。

## 選択肢

| 案 | 利点 | 欠点 | 結果 |
| --- | --- | --- | --- |
| 1番CANH、2番CANL | 未確認（当時の記録に無い） | 未確認（当時の記録に無い） | 採用 |

## 判断理由

| 理由 | 根拠の種類 | 根拠 |
| --- | --- | --- |
| 未確認（当時の記録に無い） | 方針 | なし |

## 影響

| 反映先 | 変える内容 | 状態 |
| --- | --- | --- |
| 現在の設計 | 置き換わったので使わない | 不要 |

## 未決定のこと

なし

## 見直す条件

なし
