---
type: decision
template_version: 1
id: 2026-10-02_tail-can-connector-tvs
title: TailのCANコネクタをXA 3極、TVSをPESD2CANFD24V-Tとする
date: 2026-10-02
updated: 2026-12-23
status: 置換済み
targets: [tail]
decided_by: masakinumata
supersedes: []
superseded_by: [2026-10-12_shared-can-bus, 2026-11-30_can-tvs-esd2canfd24]
summary: CANコネクタをXA 3極、TVSをNexperia品とした。コネクタは2026-10-12、TVSは2026-11-30に変更
---

# TailのCANコネクタをXA 3極、TVSをPESD2CANFD24V-Tとする

## 決定事項

| ID | 決定 | 適用範囲 |
| --- | --- | --- |
| DEC-01 | 当時のテール側CANコネクタは JST XA 3極（CANH / CANL / GND）。2026-10-05の追補でXA 4極へ変更済み。 | Tail |
| DEC-02 | CAN TVSは Nexperia PESD2CANFD24V-T を使用する | Tail |

### 置き換えた決定

この決定は、次の決定に置き換わった。

- [操舵と計測を同じCANにつなぎコネクタをXA 4極とする](2026-10-12_shared-can-bus.md)
- [CAN用TVSをESD2CANFD24DBZRQ1にする](2026-11-30_can-tvs-esd2canfd24.md)

## 背景

当時の判断ログ（2026-10-01〜2026-10-02「テール操舵基板 詳細設計」）から移した。

## 選択肢

| 案 | 利点 | 欠点 | 結果 |
| --- | --- | --- | --- |
| XA 3極とPESD2CANFD24V-T | 未確認（当時の記録に無い） | 未確認（当時の記録に無い） | 採用 |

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
