---
type: decision
template_version: 1
id: 2026-12-29_cockpit-layout-review
title: Cockpitの配線を見直し、R642をESP32側に置く
date: 2026-12-29
updated: 2026-12-29
status: 採用
targets: [cockpit]
decided_by: masakinumata
supersedes: []
superseded_by: []
summary: 配線レビューを受けて、ADCのSPI、I2C、SDの配線を引き直す。MISOのプルアップR642をESP32側に、C506をU502の電源ピンの近くに置く
---

# Cockpitの配線を見直し、R642をESP32側に置く

## 決定事項

| ID | 決定 | 適用範囲 |
| --- | --- | --- |
| DEC-01 | MISOのプルアップR642を、ADC側ではなくESP32のGPIO38の近くに置く | Cockpit |
| DEC-02 | C506をU502の電源ピン（6番、7番）の近くに置く | Cockpit |
| DEC-03 | ADCのSPI、I2C、SDのCMDとDAT0を引き直し、L3の電源線の真上を通る長さを減らす | Cockpit |
| DEC-04 | ビアの穴を部品のパッドに掛けない。手実装するU201の中央パッドは除く | Cockpit |
| DEC-05 | U204の放熱用に、VDD_USBの銅箔をL1とL4に置く | Cockpit |

回路、部品、定数は変えない。変更は [Hardの変更](https://github.com/wasa-birdman-43rd/Hard/pull/10) にある。

## 背景

2026-12-29に、[Hardの `62d38e3`](https://github.com/wasa-birdman-43rd/Hard/commit/62d38e3d1cd59e0dc06a30f9161b024dd955c735) の配線を外部のAIでレビューした。指摘を配線データで確かめたところ、次の点が当てはまった。

- R642がADC側にあり、GPIO38まで29 mm離れていた。途中の線が切れるとGPIO38が浮き、仕様§8.6の「断線で全ビット1」が成り立たない。
- SCLKがL3の電源線の真上を13.4 mm通り、SCLとも8.4 mm並走していた。
- 4か所で、ビアの穴が部品のパッドに最大0.075 mm掛かっていた。はんだがビアに吸われるおそれがある。

## 選択肢

| 案 | 利点 | 欠点 | 結果 |
| --- | --- | --- | --- |
| 当てはまる所だけを直す | 電源まわりと部品の配置をほとんど変えない | 引き直した線の確認が要る | 採用 |
| 直さずに試作する | 作業がない | R642の問題は、試作では気付きにくい | 不採用 |

## 判断理由

| 理由 | 根拠の種類 | 根拠 |
| --- | --- | --- |
| 断線を検出できるようにする | 計算 | R642とGPIO38の距離が29.3 mmから2.1 mmになる |
| SCLKのノイズを減らす | 計算 | L3の電源線の上が13.4 mmから3.3 mmになり、I2Cとの並走（間隔0.7 mm未満）がなくなる |
| はんだ付けの不良を避ける | 計算 | ビアの穴が、すべてのSMDパッドから0.1 mm以上離れる（U201の中央パッドを除く） |

長さと距離は配線データから計算した。波形と温度は測っていない。

## 影響

| 反映先 | 変える内容 | 状態 |
| --- | --- | --- |
| [Cockpit仕様](../../specifications/cockpit_control_board_spec.md) v1.9 | §8.4の配置、§8.14の配線の表、§11.1の5 | 反映済み |
| [Hard](https://github.com/wasa-birdman-43rd/Hard/pull/10) | Cockpitの基板データ | 反映済み |

## 未決定のこと

- SDのCMDは、全長が52 mmから60 mmに伸びた。20 MHzで動くかは未確認。
- U204の温度は未確認。仕様§16.6のVER-607で測る。

## 見直す条件

試作で、ADCの読み取り誤り、SDの読み書きの誤り、またはU204の過熱が出るとき。
