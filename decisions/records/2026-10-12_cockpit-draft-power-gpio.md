---
type: decision
template_version: 1
id: 2026-10-12_cockpit-draft-power-gpio
title: Cockpitの初期案（電源、電流監視、GPIO）
date: 2026-10-12
updated: 2026-12-23
status: 置換済み
targets: [cockpit]
decided_by: masakinumata
supersedes: []
superseded_by: [2026-12-18_cockpit-spec-v1-1, 2026-12-18_cockpit-board-composition, 2026-12-18_cockpit-gpio]
summary: AP63200、INA226 2台、内蔵ADCなどの初期案。2026-12-18の仕様v1.1で置き換え
---

# Cockpitの初期案（電源、電流監視、GPIO）

## 決定事項

| ID | 決定 | 適用範囲 |
| --- | --- | --- |
| DEC-01 | 専用2S LiPo、AP63200、USB AP7361C-33、TPS2116主電源優先構成。 | Cockpit |
| DEC-02 | INA226を2個搭載し、降圧前と3.3 V負荷側の電圧・電流を測定する。 | Cockpit |
| DEC-03 | 共通GPIO: CAN TX/RX=4/5、TPS2116 ST=9、WDI=15、I2C SCL/SDA=16/17、USB=19/20、TCAN STB=40、ERROR/STAT=41/42、UART=43/44。 | Cockpit、Tail |
| DEC-04 | コックピット固有のGPIO割当はADCが6/7、トリムUP/DOWNが10/11。 | Cockpit |

### 置き換えた決定

この決定は、次の決定に置き換わった。

- [CockpitをTailの実回路から作る設計仕様v1.1を確定する](2026-12-18_cockpit-spec-v1-1.md)
- [Cockpitの電流監視、CANコネクタ、表示、外形を決める](2026-12-18_cockpit-board-composition.md)
- [CockpitのGPIOをTailとそろえて割り当てる](2026-12-18_cockpit-gpio.md)

## 背景

判断ログの「2026-10-05〜2026-10-12 — コックピット設計・整合性レビュー・BBM」から移した。

## 選択肢

| 案 | 利点 | 欠点 | 結果 |
| --- | --- | --- | --- |
| AP63200、INA226×2、内蔵ADC | 未確認（当時の記録に無い） | 未確認（当時の記録に無い） | 採用 |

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
