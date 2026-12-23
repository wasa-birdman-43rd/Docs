---
type: decision
template_version: 1
id: 2026-11-29_tail-ics-rx-lvc1g125
title: ICSの受信側をSN74LVC1G125DBVRにする
date: 2026-11-29
updated: 2026-12-23
status: 置換済み
targets: [tail]
decided_by: masakinumata
supersedes: [2026-10-02_tail-ics-lv1t125]
superseded_by: [2026-11-30_tail-ics-rx-lvc1g97]
summary: 受信をSN74LVC1G125DBVRとした。入力遷移の条件を満たせない恐れがあり、2026-11-30に変更
---

# ICSの受信側をSN74LVC1G125DBVRにする

## 決定事項

| ID | 決定 | 適用範囲 |
| --- | --- | --- |
| DEC-01 | TXをTXU0101DBVR、RXをSN74LVC1G125DBVRとする設計採用案。送信はVCCA=3.3V_LOGIC、VCCB=5V_ICS、OE=ICS_EN。受信はVCC=3.3V_LOGIC、/OE=ICS_EN。NOTを削除しIC2個とする。 | Tail。送信側は [別の記録](2026-11-29_tail-ics-tx-txu0101.md) で今も有効 |

### 置き換えた決定

この決定は、次の決定に置き換わった。

- [ICSの受信側をシュミット入力のSN74LVC1G97DBVRにする](2026-11-30_tail-ics-rx-lvc1g97.md)

## 背景

判断ログの「2026-11-29 — ICS変換のHi-Z定格・部分電源遮断再レビュー」から移した。

## 選択肢

| 案 | 利点 | 欠点 | 結果 |
| --- | --- | --- | --- |
| SN74LVC1G125DBVR | 5.5 Vの入力を許容する | 入力遷移の条件が10 ns/Vで、シュミット入力を持たない | 採用 |

## 判断理由

| 理由 | 根拠の種類 | 根拠 |
| --- | --- | --- |
| 未確認（当時の記録に無い） | 方針 | なし |

## 影響

| 反映先 | 変える内容 | 状態 |
| --- | --- | --- |
| 現在の設計 | 置き換わったので使わない | 不要 |

## 未決定のこと

LVC1G125はシュミット入力を持たず、3.3 V時の入力遷移条件は10 ns/V。実SIO波形で適合を確認し、満たさない場合はシュミット入力を使う受信方式へ再設計する。115200 bpsという低速だけでは条件を免除できない。

## 見直す条件

なし
