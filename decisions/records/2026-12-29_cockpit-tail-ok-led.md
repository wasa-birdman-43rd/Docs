---
type: decision
template_version: 1
id: 2026-12-29_cockpit-tail-ok-led
title: CockpitにTailとの通信を示すLEDを加える
date: 2026-12-29
updated: 2027-01-01
status: 採用
targets: [cockpit]
decided_by: 電装班
supersedes: []
superseded_by: []
summary: 緑のLED（TAIL_OK、D210）と470 Ω（R217）をGPIO6につなぎ、Tailから受信できている間に点灯させる
---

# CockpitにTailとの通信を示すLEDを加える

## 決定事項

| ID | 決定 | 適用範囲 |
| --- | --- | --- |
| DEC-01 | Tailと通信できているかを示す専用のLED（TAIL_OK）を載せる | Cockpit |
| DEC-02 | 緑のLED D210（KT-0805G、C2297）と470 Ω R217（C23179）を、予備だったGPIO6につなぐ。ESP32の右上、CAN_ENの近くに置く | Cockpit |

## 背景

CAN_EN（D207）はトランシーバが有効なことしか示さず、Tailがいなくても点灯する。飛行前にTailとつながっているかを、基板を見るだけで確かめるLEDがなかった。

## 選択肢

| 案 | 利点 | 欠点 | 結果 |
| --- | --- | --- | --- |
| 専用のLEDを足す | 一目で分かる。ERRORやSTATの意味と混ざらない | 部品が2個増え、GPIOの予備が1本減る | 採用 |
| ERRORの点灯で途絶を示す | 基板を変えなくてよい | ほかの異常と区別しにくい | 不採用 |

## 判断理由

| 理由 | 根拠の種類 | 根拠 |
| --- | --- | --- |
| 通信の可否を直接見えるようにする | 方針 | 本人の選択 |
| GPIO6を使う | 計算 | 端子の近くに空きがあり、既存の部品と配線を動かさずに済む。点灯と消灯だけなので、隣のCAN信号への影響は小さい（実測は未確認） |
| 部品の種類は増えない | 計算 | LEDも抵抗も、すでにCockpitで使っている品番 |

## 影響

| 反映先 | 変える内容 | 状態 |
| --- | --- | --- |
| [Cockpit仕様](../../specifications/cockpit_control_board_spec.md) v1.17 | §4、§9、§15.2 | 反映済み |
| [Hard](https://github.com/wasa-birdman-43rd/Hard/pull/17) | 回路図と基板（`32d429f`） | 反映済み |
| [Src](https://github.com/wasa-birdman-43rd/Src) | GPIO6の初期化と、受信に応じた点灯（[Src PR #19](https://github.com/wasa-birdman-43rd/Src/pull/19)） | 反映済み |

## 未決定のこと

- 消灯と判定するまでの時間：0.5 s（仮）に決まった（[2027-01-01決定](2027-01-01_can-steering-frames.md)）。
- 受信の途絶でERRORも点けるか。

## 見直す条件

- GPIO6の切り替えがCANの波形に影響すると分かったとき。
- 屋外で見えにくいとき（R217の値を変える）。
