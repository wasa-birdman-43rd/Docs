---
type: decision
template_version: 1
id: 2026-11-30_can-transceiver-tcan3413
title: CANトランシーバをTCAN3413DRに統一する
date: 2026-11-30
updated: 2026-12-23
status: 採用
targets: [cockpit, tail, measurement]
decided_by: masakinumata
supersedes: [2026-11-29_tail-can-sn65hvd230]
superseded_by: []
summary: 全基板のCANトランシーバをTCAN3413DRとし、周辺回路もそろえる
---

# CANトランシーバをTCAN3413DRに統一する

## 決定事項

| ID | 決定 | 適用範囲 |
| --- | --- | --- |
| DEC-01 | テールの2026-11-29 SN65HVD230採用方針を撤回し、コックピットと TCAN3413DR に統一する設計方針。計測基板も同品を標準候補とする。 | Cockpit、Tail。計測基板は標準候補 |
| DEC-02 | TXD/STB各10 kΩのプルアップ、VCC/VIO各100 nF＋共通10 µF、GPIO4/5/40、両端120 Ω、Classic CAN 500 kbpsを共通化する。CMCは初期実装なし。 | Cockpit、Tail。STBのGPIOは、実回路 `59cfcb4` でGPIO40からGPIO7に変更 |

### 現行仕様

現行仕様：[操舵CAN共通仕様](../../specifications/steering_can_interface.md)。

## 背景

判断ログの「2026-11-30 — CANトランシーバとTVSの統一」から移した。TVSの決定は [別の記録](2026-11-30_can-tvs-esd2canfd24.md) にある。

## 選択肢

| 案 | 利点 | 欠点 | 結果 |
| --- | --- | --- | --- |
| TCAN3413DR | TXDのドミナントタイムアウト、広いコモンモード範囲、起動時スタンバイを持つ | 未確認（当時の記録に無い） | 採用 |
| SN65HVD230 | 未確認（当時の記録に無い） | 未確認（当時の記録に無い） | 不採用 |

## 判断理由

| 理由 | 根拠の種類 | 根拠 |
| --- | --- | --- |
| TCAN3413のTXDのドミナントタイムアウト、広いコモンモード動作範囲、バス端子耐圧、起動時スタンバイモードを重視する。TVSは調達性、低容量、パッケージ、端子耐圧との整合を考慮する。DTOは配線短絡等の物理故障を防ぐものではない。 | 資料 | TCAN3413のデータシート |

## 影響

| 反映先 | 変える内容 | 状態 |
| --- | --- | --- |
| Tail仕様 §7 | 決定の内容を書く | 反映済み |
| Cockpit仕様 §7 | 決定の内容を書く | 反映済み |
| 操舵CAN共通仕様 | 決定の内容を書く | 反映済み |

## 未決定のこと

設計資料への反映。KiCadへの反映、実装時のピン番号照合、長配線・サーボ負荷・故障注入試験、過渡保護の実機確認は別途必要。過去の判断記録は履歴として維持する。

## 見直す条件

なし
