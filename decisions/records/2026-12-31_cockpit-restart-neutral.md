---
type: decision
template_version: 1
id: 2026-12-31_cockpit-restart-neutral
title: 内蔵WDTとパニックによる再起動の後は、中立待ちを省く
date: 2026-12-31
updated: 2027-01-01
status: 採用
targets: [cockpit]
decided_by: 電装班
supersedes: []
superseded_by: []
summary: Cockpitがパニックか内蔵WDTで再起動したときだけ中立待ちを省き、ADCの自己診断の合格と50 msの正常で操縦桿の指令を有効にする
---

# 内蔵WDTとパニックによる再起動の後は、中立待ちを省く

## 決定事項

| ID | 決定 | 適用範囲 |
| --- | --- | --- |
| DEC-01 | パニックか内蔵WDT（タスクWDT、割込みWDT）による再起動の後は、中立付近の500 msの確認を省く | Cockpit |
| DEC-02 | 省くときは、ADCの自己診断が合格し、その軸の値が連続50 ms正常であることを条件に、その軸の指令を有効にする | Cockpit |
| DEC-03 | 電源投入、外部WDT、電圧低下による再起動と、入力異常からの復帰では、今までどおり中立を500 ms確認する | Cockpit |

## 背景

Cockpitが飛行中に再起動すると、操縦桿を中立へ戻すまで、その軸は0指令のままになる。時間の上限は無い。操縦桿を倒し続けている場面では、舵が戻らないおそれがある。[Cockpit仕様のOPEN-15](../../specifications/cockpit_control_board_spec.md#17-未確定事項) で未決定だった。

## 選択肢

| 案 | 利点 | 欠点 | 結果 |
| --- | --- | --- | --- |
| パニックと内蔵WDTのときだけ省く | 操縦桿を離さなくても舵が戻る。地上の電源投入では中立の確認が残る | 再起動の理由で動作が変わる。操縦桿の故障で値が正常の範囲にあると、誤った値をすぐ使う | 採用 |
| いつも中立を待つ | 動作が1つで、誤った値を使いにくい | 舵が戻るまでの時間に上限が無い | 不採用 |
| いつも省く | 復帰が最も速い | 操縦桿を倒したまま電源を入れると、舵が動く | 不採用 |

## 判断理由

| 理由 | 根拠の種類 | 根拠 |
| --- | --- | --- |
| 舵が必要な場面ほど、操縦桿を倒し続けている | 推定 | 飛行の記録は無い |
| 舵の急な動きは、Tailが復帰のときの変化率の制限で抑える | 方針 | [Tail仕様](../../specifications/tail_control_board_spec.md) §13.1。実機では未確認 |
| 再起動の理由は区別できる。ただし、外部WDTは電源投入と区別できない | 資料 | [ESP-IDF v5.5.3のソース](https://github.com/espressif/esp-idf/blob/v5.5.3/components/esp_system/port/soc/esp32s3/reset_reason.c)、[Cockpit仕様](../../specifications/cockpit_control_board_spec.md) §12.6 |

## 影響

| 反映先 | 変える内容 | 状態 |
| --- | --- | --- |
| [Cockpit仕様](../../specifications/cockpit_control_board_spec.md) v1.23 | §8.8、§12.4、§13、§17 | 反映済み |
| [ファームウェア設計](../../specifications/firmware_design.md) | §7.3、§12 | 反映済み |
| Src | 再起動の理由で、中立待ちを省くかを決める（[Src PR #8](https://github.com/wasa-birdman-43rd/Src/pull/8)） | 反映済み |
| Src | ADCの自己診断との組合せ。ADCを作るまで、入力は始まらない（[Src PR #17](https://github.com/wasa-birdman-43rd/Src/pull/17)） | 反映済み |

## 未決定のこと

- 省いたときに、停止から舵が戻るまでの時間（未測定）

## 見直す条件

- 再起動の試験で、舵が急に動くと分かったとき
- 操縦桿の故障が再起動につながる不具合が見つかったとき
