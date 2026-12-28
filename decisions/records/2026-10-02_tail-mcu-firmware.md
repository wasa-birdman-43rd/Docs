---
type: decision
template_version: 1
id: 2026-10-02_tail-mcu-firmware
title: TailのMCUとタスクの優先順位
date: 2026-10-02
updated: 2026-12-23
status: 採用
targets: [tail]
decided_by: masakinumata
supersedes: []
superseded_by: []
summary: TailはESP32-S3-WROOM-1-N16R8とFreeRTOSを使い、CAN受信を最優先にする
---

# TailのMCUとタスクの優先順位

## 決定事項

| ID | 決定 | 適用範囲 |
| --- | --- | --- |
| DEC-01 | MCU: ESP32-S3-WROOM-1-N16R8 | Tail |
| DEC-02 | 開発環境: PlatformIO | Tail。フレームワークは [2026-12-23の決定](2026-12-23_firmware-esp-idf.md) でESP-IDFに確定 |
| DEC-03 | FreeRTOSのタスクをCAN受信、操舵・ICS、CAN送信に分ける | Tail |
| DEC-04 | 基本の優先順位はCAN受信 > 操舵・ICS > CAN送信とする | Tail |

## 背景

当時の判断ログ（2026-10-01〜2026-10-02「テール操舵基板 詳細設計」）から移した。

## 選択肢

| 案 | 利点 | 欠点 | 結果 |
| --- | --- | --- | --- |
| ESP32-S3とFreeRTOS | 「判断理由」のとおり | 未確認（当時の記録に無い） | 採用 |

## 判断理由

| 理由 | 根拠の種類 | 根拠 |
| --- | --- | --- |
| 操舵通信とサーボ処理を計測処理から分離し、操舵を最優先で生存させるため。 | 方針 | なし |

## 影響

| 反映先 | 変える内容 | 状態 |
| --- | --- | --- |
| Tail仕様 §4、§12 | 決定の内容を書く | 反映済み |

## 未決定のこと

なし

## 見直す条件

なし
