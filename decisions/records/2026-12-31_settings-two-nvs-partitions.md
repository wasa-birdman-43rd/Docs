---
type: decision
template_version: 1
id: 2026-12-31_settings-two-nvs-partitions
title: 設定を、2つに分けたNVSの区画に保存する
date: 2026-12-31
updated: 2026-12-31
status: 採用
targets: [cockpit, tail]
decided_by: 電装班
supersedes: []
superseded_by: []
summary: 設定はNVSの区画を2つに分けて1組ずつ保存する。まずこの方法を試し、起動時の書込みなどが問題なら専用の形式に替える
---

# 設定を、2つに分けたNVSの区画に保存する

## 決定事項

| ID | 決定 | 適用範囲 |
| --- | --- | --- |
| DEC-01 | 標準のNVSとは別に、設定用のNVSの区画を2つ（`cfg_a`、`cfg_b`）設け、設定を1組ずつ保存する | Cockpit、Tail |
| DEC-02 | 区画は別々に初期化し、片方が失敗しても、もう片方を使う | Cockpit、Tail |
| DEC-03 | 初期化に失敗しても、自動では消去しない。消去するのは、整備モードで設定を保存し直すときだけとする | Cockpit、Tail |

まず試すための決定で、試作の結果で見直す。

## 背景

Tailの設定は2組保存すると決めた（[2026-12-30の決定](2026-12-30_tail-settings-and-startup.md)）。同じNVSの区画に名前を変えて2組書くと、同じページに入り得るので、1か所の破損で両方を失うおそれがある。Cockpitも同じ部品を使い、保存の処理を1つにする。

## 選択肢

| 案 | 利点 | 欠点 | 結果 |
| --- | --- | --- | --- |
| NVSの区画を2つに分ける | ESP-IDFの保存の処理を使える。1か所の破損で両方を失わない | 起動時に、NVSが書込みを行うことがある | 採用 |
| NVSを使わず、専用の区画に固定の形で書く | 起動時は読むだけで済む | 保存の処理を自作する | 不採用 |
| 1つのNVSに2組書く | 区画を変えなくて済む | 同じページに入り得る | 不採用 |

## 判断理由

| 理由 | 根拠の種類 | 根拠 |
| --- | --- | --- |
| ページのヘッダが壊れると、そのページの値は読めなくなる | 資料 | [ESP-IDF v5.5.3のNVSの説明](https://github.com/espressif/esp-idf/blob/v5.5.3/docs/en/api-reference/storage/nvs_flash.rst) |
| 前回の移動と消去が途中で切れていると、NVSは次の起動で続きを行う | 資料 | 同上 |
| 保存の処理を自作しない方が、不具合を作り込みにくい | 方針 | 同じ働きの処理がESP-IDFにある |

## 影響

| 反映先 | 変える内容 | 状態 |
| --- | --- | --- |
| [Cockpit仕様](../../specifications/cockpit_control_board_spec.md) v1.23 | §12.4、§12.6の規則7 | 反映済み |
| [Tail仕様](../../specifications/tail_control_board_spec.md) v1.17 | §13.1 | 反映済み |
| [ファームウェア設計](../../specifications/firmware_design.md) | §10.1、§12 | 反映済み |
| [整備ソフト](../../specifications/maintenance_tool.md) §7 | 保存先 | 反映済み |
| Src | 区画の表と、保存の処理（[PR #6](https://github.com/wasa-birdman-43rd/Src/pull/6)） | 反映済み |

## 未決定のこと

- 区画の大きさ。標準のNVSと同じ24 KBずつとする案がある
- 保存で処理が止まる時間と、起動時の初期化にかかる時間（未測定）

## 見直す条件

- 起動時の初期化やNVSの書込みで、再起動が1 s以内に終わらないと分かったとき
- 書込みの途中で電源を切る試験で、両方の設定が使えなくなったとき
