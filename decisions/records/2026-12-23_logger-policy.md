---
type: decision
template_version: 1
id: 2026-12-23_logger-policy
title: loggerの記録方針を決定
date: 2026-12-23
updated: 2026-12-23
status: 採用
targets: [cockpit, tail, measurement]
decided_by: masakinumata
supersedes: []
superseded_by: []
summary: Tailは記録を基板内に残さずCANで約50 Hz送り、容量が足りなくなったら古いデータから上書きし、USB給電の整備中も記録し、時刻同期にsession_idを載せる
---

# loggerの記録方針を決定

## 決定事項

| ID | 決定 | 適用範囲 |
| --- | --- | --- |
| DEC-01 | Tailは実位置、電流などを約50 HzでCANへ送る。基板内には記録を残さない（microSDを載せず、PSRAMにも履歴を持たない） | Tail |
| DEC-02 | 容量が足りなくなったら、古いデータから上書きする | Cockpitの診断記録、計測基板 |
| DEC-03 | USB給電での整備中も記録する | Cockpitの診断記録 |
| DEC-04 | 起動ごとに変わる番号 `session_id` を、CANの時刻同期に載せる | Cockpit（送信）、Tail・計測基板（受信） |

## 背景

Cockpitの診断記録は作り方の規則が [Cockpit仕様 §15.6](../../specifications/cockpit_control_board_spec.md#156-診断記録microsd未凍結) にあるが、容量切れ、整備中の記録、`session_id` の扱いが未決定だった。Tailは「記録/送信」とだけ書かれ、どこに残すかが決まっていなかった。[loggerの要件](../../specifications/logger_requirements.md) をまとめるにあたって決めた。

## 選択肢

| 案 | 利点 | 欠点 | 結果 |
| --- | --- | --- | --- |
| Tail：CANで送るだけ | 基板を変えずに済み、ファームウェアも単純 | CANが切れている間の実位置と電流は残らない | 採用 |
| Tail：CANに加えてPSRAMに直近の履歴を残す | CANが飛行中に復帰すれば、切れていた間の履歴も送れる | 電源を切ると消える。着水後はすぐに電池を外すので、飛行後に読み出せない | 不採用 |
| Tail：microSDを載せる | CANと電源が切れても残る | 基板の変更が要る | 不採用 |
| 容量切れ：古いデータから上書きする | 記録が止まらず、最新の飛行が必ず残る | 吸い出していない古い記録が消える | 採用 |
| 容量切れ：止める | 前の飛行の記録を消さない | 満杯に気付かないと、その飛行の記録が残らない | 不採用 |
| 整備中（USB給電）：記録する | 地上試験でlogger自体の不具合を見つけられる | 飛行の記録に整備の記録が混ざる | 採用 |
| 整備中（USB給電）：記録しない | 飛行の記録だけになる | 記録の動作を机上で確かめにくい | 不採用 |
| 時刻同期に `session_id` を載せる | 各基板の記録を、起動ごとに対応づけられる | 時刻同期のペイロードを使う | 採用 |
| 時刻同期に載せない | ペイロードが空く | Cockpitが再起動すると時刻が0に戻り、どの起動の記録か区別しにくい | 不採用 |

## 判断理由

| 理由 | 根拠の種類 | 根拠 |
| --- | --- | --- |
| 着水後はすぐに電池を外すので、PSRAMの履歴は飛行後に読み出せない | 方針 | [Cockpit仕様 §16.3](../../specifications/cockpit_control_board_spec.md#163-運用上の注意) |
| 8 GBでも約45〜85時間分あり、カードは毎日吸い出すので、必要な記録が上書きされることはまずない | 計算 | [Cockpit仕様 §15.6](../../specifications/cockpit_control_board_spec.md#156-診断記録microsd未凍結)（約26〜50 kB/s） |
| 地上試験で記録の不具合を見つけたい | 方針 | [loggerの要件](../../specifications/logger_requirements.md) |
| 3台の記録を、起動ごとに対応づける必要がある | 方針 | [loggerの要件](../../specifications/logger_requirements.md) |

## 影響

| 反映先 | 変える内容 | 状態 |
| --- | --- | --- |
| loggerの要件 | 3台共通の要件として新しく作る | 反映済み |
| Cockpit仕様 §13.6、§13.7、§15.6、§16.1、§16.3、§18.6、§19.3 | 上書き、`session_id`、整備中の記録を反映し、容量切れで止まる記述を外す | 反映済み |
| Tail仕様 §1、§4 | 記録を基板内に残さず、CANで送ると明記する | 反映済み |
| 操舵CAN共通仕様 §3、§5、CAN ID台帳 | Tailの状態の周期と、`session_id` を載せることを加える | 反映済み |
| Src | 記録、Tailの状態送信、`session_id` の実装 | 未反映 |

## 未決定のこと

- Tailの状態を送るCAN IDとペイロード
- `session_id` のビット幅、生成方法、`boot_id` との使い分け。飛行中は内蔵フラッシュに書かない方針なので、フラッシュに起動回数を書いて数える方法は使えない
- 計測基板の記録媒体、記録項目、周期。整備中の記録を計測基板でも行うか

CockpitがSDの書込み待ちにPSRAMを使うかは、この決定に含まない（[Cockpit仕様 §19.3](../../specifications/cockpit_control_board_spec.md#193-ファームウェアで決めること未凍結)）。

## 見直す条件

結合試験や飛行でCANが切れ、その間のTailの動きが分からないと原因を特定できなかったとき。
