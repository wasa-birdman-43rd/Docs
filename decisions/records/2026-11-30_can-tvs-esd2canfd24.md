---
type: decision
template_version: 1
id: 2026-11-30_can-tvs-esd2canfd24
title: CAN用TVSをESD2CANFD24DBZRQ1にする
date: 2026-11-30
updated: 2026-12-23
status: 置換済み
targets: [cockpit, tail, measurement]
decided_by: masakinumata
supersedes: [2026-10-02_tail-can-connector-tvs]
superseded_by: [2026-12-12_can-tvs-esd2can24]
summary: CAN用TVSをESD2CANFD24DBZRQ1とした。2026-12-12に基準品をESD2CAN24DBZRQ1へ変更
---

# CAN用TVSをESD2CANFD24DBZRQ1にする

## 決定事項

| ID | 決定 | 適用範囲 |
| --- | --- | --- |
| DEC-01 | CAN用TVSは旧PESD2CANFD24V-Tから TI ESD2CANFD24DBZRQ1（SOT-23、24 V、双方向2ch、AEC-Q101）に変更する。旧品のDigiKey在庫がないとの本人申告に基づく。発注時に在庫・単価を再確認する。 | 全基板 |

### 置き換えた決定

この決定は、次の決定に置き換わった。

- [CAN用TVSの基準品をESD2CAN24DBZRQ1にする](2026-12-12_can-tvs-esd2can24.md)

## 背景

判断ログの「2026-11-30 — CANトランシーバとTVSの統一」から移した。

## 選択肢

| 案 | 利点 | 欠点 | 結果 |
| --- | --- | --- | --- |
| ESD2CANFD24DBZRQ1 | 調達性、低容量、パッケージ、端子耐圧との整合 | 未確認（当時の記録に無い） | 採用 |

## 判断理由

| 理由 | 根拠の種類 | 根拠 |
| --- | --- | --- |
| 旧品PESD2CANFD24V-TのDigiKey在庫が無い（本人申告）。 | 方針 | なし |

## 影響

| 反映先 | 変える内容 | 状態 |
| --- | --- | --- |
| 現在の設計 | 置き換わったので使わない | 不要 |

## 未決定のこと

なし

## 見直す条件

なし
