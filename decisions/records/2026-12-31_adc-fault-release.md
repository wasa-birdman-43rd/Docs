---
type: decision
template_version: 1
id: 2026-12-31_adc-fault-release
title: ADC異常の候補は、新しい異常が50 ms無ければ解除する
date: 2026-12-31
updated: 2026-12-31
status: 採用
targets: [cockpit]
decided_by: 電装班
supersedes: []
superseded_by: []
summary: ADC異常の候補は新しい異常が連続50 ms無ければ解除し、そのとき100 msの窓の計数を消す
---

# ADC異常の候補は、新しい異常が50 ms無ければ解除する

## 決定事項

| ID | 決定 | 適用範囲 |
| --- | --- | --- |
| DEC-01 | ADC異常の候補は、「新しい異常が連続50 ms無い」ことで解除する | Cockpit |
| DEC-02 | 解除したときに、100 msの窓で数えた異常の数を消す | Cockpit |

## 背景

ADC異常は、100 msの間に10フレーム以上の異常で候補になり、候補が100 ms続くと確定して両軸が0になる。解除の条件に100 msの計数を含めると、1回の雑音で続いた異常が窓に残り、すでに直っていても確定に進み得る。[Cockpit仕様のOPEN-24](../../specifications/cockpit_control_board_spec.md#17-未確定事項) で未決定だった。

## 選択肢

| 案 | 利点 | 欠点 | 結果 |
| --- | --- | --- | --- |
| 新しい異常が50 ms無ければ解除し、計数を消す | 一時的な雑音から早く戻る | 50 msより長い間隔で繰り返す異常は、確定しにくい | 採用 |
| CRCERR_INのクリアで説明できる一連の異常を、1件と数える | 原因に沿って数えられる | 判定が複雑になる | 不採用 |
| 今の計数のままにする | 変更が要らない | SDIの1回の化けでも、確定に進み得る | 不採用 |

## 判断理由

| 理由 | 根拠の種類 | 根拠 |
| --- | --- | --- |
| SDI側の1回の化けでは、異常が数ms続く | 資料 | [Cockpit仕様](../../specifications/cockpit_control_board_spec.md) §8.6の表 |
| 窓は100 msで、確定までの時間も100 msなので、計数を残すと、直った後も確定に進み得る | 計算 | 同上 |

## 影響

| 反映先 | 変える内容 | 状態 |
| --- | --- | --- |
| [Cockpit仕様](../../specifications/cockpit_control_board_spec.md) v1.23 | §8.6、§17 | 反映済み |
| [ファームウェア設計](../../specifications/firmware_design.md) | §12 | 反映済み |
| Src | ADC異常の判定（[PR #5](https://github.com/wasa-birdman-43rd/Src/pull/5)） | 反映済み |

## 未決定のこと

- 解除を繰り返していることに気付くため、解除の回数を数えてCANで送ること（案）

## 見直す条件

- 試験で、繰り返す異常が確定しないまま残ると分かったとき
