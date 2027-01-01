---
type: decision
template_version: 1
id: 2026-12-30_steering-direction
title: ラダーとエレベーターの正方向を舵面の向きで決定
date: 2026-12-30
updated: 2027-01-01
status: 採用
targets: [cockpit, tail, measurement]
decided_by: 電装班
supersedes: []
superseded_by: []
summary: ラダーは後縁が右、エレベーターは後縁が上を＋とし、サーボの取付けの違いはTailの設定で吸収する
---

# ラダーとエレベーターの正方向を舵面の向きで決定

## 決定事項

| ID | 決定 | 適用範囲 |
| --- | --- | --- |
| DEC-01 | ラダーは、機体の後ろから見て後縁が右へ動く向きを＋とする | 操舵CANの指令、適用した指令、実位置 |
| DEC-02 | エレベーターは、後縁が上へ動く向きを＋とする。トリムも同じ | 同上 |
| DEC-03 | 操縦桿は、右へ倒す、手前へ引く向きを＋とする | Cockpit |
| DEC-04 | 操縦桿の取付けと配線の違いはCockpitの設定で、サーボとリンク機構の違いはTailの設定で吸収する | Cockpit、Tail |

## 背景

[操舵CAN共通仕様](../../specifications/steering_can_interface.md) では、正方向が未決定だった。決めないと、CockpitとTailで符号の解釈が食い違い、舵が逆に動くおそれがある。

[42代の操舵コード](https://github.com/wasa-birdman-43rd/42ndSrc/blob/main/servo_control_mega/servo_control_mega/src/main.cpp) では、入力とサーボの数値の関係は分かるが、その数値で舵面がどちらへ動くかは書かれていない。

## 選択肢

| 案 | 利点 | 欠点 | 結果 |
| --- | --- | --- | --- |
| 舵面の向きで定義する | サーボの取付けが変わっても、CANの値の意味が変わらない | Tailに向きの設定が要る | 採用 |
| 42代のサーボの数値の増減に合わせる | 42代の値と比べやすい | 取付けが変わると意味が変わる。42代の舵面の向きを示す記録が見つかっていない | 不採用 |

## 判断理由

| 理由 | 根拠の種類 | 根拠 |
| --- | --- | --- |
| 舵面を目で見て、符号が正しいかを確かめられる | 方針 | 飛行前点検で、操縦桿と舵面の向きを目視で確認する（[Cockpit仕様 §14.1](../../specifications/cockpit_control_board_spec.md#141-運用上の注意)） |

## 影響

| 反映先 | 変える内容 | 状態 |
| --- | --- | --- |
| [操舵CAN共通仕様](../../specifications/steering_can_interface.md) §3、§5 | 決定を§3へ加え、未決定事項から除く | 反映済み |
| [Tailの状態を送るCANメッセージ（提案）](2026-12-23_tail-status-can.md) | 未決定のことから正方向を除く | 反映済み |
| Src | 符号の変換と、向きの設定（Tailは [Src PR #4](https://github.com/wasa-birdman-43rd/Src/pull/4)、Cockpitは [Src PR #5](https://github.com/wasa-birdman-43rd/Src/pull/5)） | 反映済み |

## 未決定のこと

- 42代で、操縦桿とトリムのUPをどちらへ動かすと機首が上がったか。パイロットの操作の向きを変えないために確かめる

## 見直す条件

- パイロットの操作の向きが、DEC-03と合わないと分かったとき（操縦桿の向きの設定で直せるかを先に確かめる）
