---
type: decision
template_version: 1
id: 2026-10-02_tail-usb-and-power-mux
title: TailのUSBの使い方と電源切替の優先順位
date: 2026-10-02
updated: 2026-12-23
status: 採用
targets: [tail]
decided_by: masakinumata
supersedes: []
superseded_by: []
summary: USBはデバイス専用でロジックだけに給電し、TPS2116で主電源側の3.3 Vを優先する
---

# TailのUSBの使い方と電源切替の優先順位

## 決定事項

| ID | 決定 | 適用範囲 |
| --- | --- | --- |
| DEC-01 | USB 2.0デバイス専用 | Tail |
| DEC-02 | CC1・CC2は各5.1 kΩでGNDへ接続 | Tail |
| DEC-03 | D+・D−に各22 Ωの直列抵抗 | Tail |
| DEC-04 | USB給電はロジックのみ。サーボへは供給しない | Tail |
| DEC-05 | 主電源：AP63200 -> 3.3V_MAIN | 当初の部品。降圧ICは2026-11-29にLMR51420へ変更 |
| DEC-06 | TPS2116で 3.3V_MAIN を優先、3.3V_USB をバックアップ | Tail |
| DEC-07 | MUX出力を 3.3V_LOGIC とする | Tail。ネット名は後にVDDへ変更 |
| DEC-08 | USB Type-Cのシェル・シールドは 330 Ω ∥ 0.1 µF でPCB GNDへ接続する | Tail |

## 背景

当時の判断ログ（2026-10-01〜2026-10-02「テール操舵基板 詳細設計」）から移した。 USBコネクタ、ESD保護、USB用LDOの初期の品番は [制御電源の初期構成](2026-10-02_tail-control-power.md) にあり、置き換わっている。

## 選択肢

| 案 | 利点 | 欠点 | 結果 |
| --- | --- | --- | --- |
| TPS2116で主電源を優先 | 未確認（当時の記録に無い） | 未確認（当時の記録に無い） | 採用 |

## 判断理由

| 理由 | 根拠の種類 | 根拠 |
| --- | --- | --- |
| 未確認（当時の記録に無い） | 方針 | なし |

## 影響

| 反映先 | 変える内容 | 状態 |
| --- | --- | --- |
| Tail仕様 §5、§8 | 決定の内容を書く | 反映済み |

## 未決定のこと

TPS2116周辺定数の最終確認。

## 見直す条件

なし
