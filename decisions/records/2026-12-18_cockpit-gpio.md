---
type: decision
template_version: 1
id: 2026-12-18_cockpit-gpio
title: CockpitのGPIOをTailとそろえて割り当てる
date: 2026-12-18
updated: 2026-12-23
status: 採用
targets: [cockpit]
decided_by: masakinumata
supersedes: [2026-10-12_cockpit-draft-power-gpio]
superseded_by: []
summary: 共通機能はTailと同じGPIO、ADCのSPIは38〜40と47、microSDは8〜10、13、14、48とする
---

# CockpitのGPIOをTailとそろえて割り当てる

## 決定事項

| ID | 決定 | 適用範囲 |
| --- | --- | --- |
| DEC-01 | ADCのSPIはGPIO38〜40・47、microSDはGPIO8〜10・13・14・48とする。 | Cockpit |
| DEC-02 | トリム＝GPIO11・12。 | Cockpit |
| DEC-03 | Tailと共通の機能は、Tailと同じGPIOに置く：CAN 4/5/7、WDI 15、I2C 16/17、USB 19/20、TPS2116 ST 21、LED 41/42。 | Cockpit |
| DEC-04 | 予備はGPIO1・2・6・18。 | Cockpit |

## 背景

判断ログの「2026-12-18 — Cockpit設計仕様v1.1の確定（電源保護・外付けADC・診断記録・GPIO）」から移した。「設計で決めたこと（根拠）」と記録されている。

## 選択肢

| 案 | 利点 | 欠点 | 結果 |
| --- | --- | --- | --- |
| Tailと同じGPIOに置く | ファームウェアのピン定義を共通化できる | 未確認（当時の記録に無い） | 採用 |
| 旧草案の割当 | 未確認（当時の記録に無い） | ジョイスティックのGPIO7がTailのCAN_STBと衝突する | 不採用 |

## 判断理由

| 理由 | 根拠の種類 | 根拠 |
| --- | --- | --- |
| 操舵に必須のADCに、ADC兼用でなく、CAN・USBから遠いピンを使う。 | 方針 | なし |
| 任意機能のSDは、モジュール下辺に集まるピンに置く。 | 方針 | なし |
| SDはSDMMCホストの1ビットモードとし、ADCのSPIとバスを共有しない。カードがbusyの間もバスを握るため。 | 資料 | ESP32-S3のSDMMCホスト |
| 旧草案のジョイスティック＝GPIO6・7は、TailのCAN_STB（GPIO7）と衝突していた。 | 資料 | Hard `feature/Tail` `59cfcb4` |

## 影響

| 反映先 | 変える内容 | 状態 |
| --- | --- | --- |
| Cockpit仕様 §4 | 割当を書く | 反映済み |
| Src `firmware/common/board/pins.hpp` | 割当を定義する | 反映済み |

## 未決定のこと

なし

## 見直す条件

なし
