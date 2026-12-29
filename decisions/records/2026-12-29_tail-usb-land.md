---
type: decision
template_version: 1
id: 2026-12-29_tail-usb-land
title: TailのUSBコネクタのGNDランドを短くする
date: 2026-12-29
updated: 2026-12-29
status: 採用
targets: [tail]
decided_by: masakinumata
supersedes: []
superseded_by: []
summary: USB201のGNDランドを0.06 mm短くして、位置決め穴との間隔を0.25 mm以上にする。Cockpitと同じ修正
---

# TailのUSBコネクタのGNDランドを短くする

## 決定事項

| ID | 決定 | 適用範囲 |
| --- | --- | --- |
| DEC-01 | USB201のGNDランド（A1・B12、A12・B1）を、位置決め穴の側だけ0.06 mm短くする（1.15→1.09 mm） | Tail |

回路、部品、配線は変えない。

## 背景

Cockpitの再レビューで、USB201の位置決め穴とGNDランドの間隔が、基板の規則より狭いことを指摘された（[Cockpitの記録](2026-12-29_cockpit-second-review.md)）。Tailも同じコネクタと同じランドを使い、KiCadのDRCではこの4件を除外扱いにしていた。Tailは未発注なので、Cockpitに合わせて直す。

## 選択肢

| 案 | 利点 | 欠点 | 結果 |
| --- | --- | --- | --- |
| ランドを0.06 mm短くする | 基板の規則を満たし、Cockpitと同じになる | メーカー推奨のランド（1.15 mm）と少し違う | 採用 |
| 推奨のまま発注する | 変更がない | 間隔が0.194 mmのまま残り、工場から確認が来るおそれがある | 不採用 |

## 判断理由

| 理由 | 根拠の種類 | 根拠 |
| --- | --- | --- |
| 位置決め穴とランドが近い | 計算 | KiCadのDRCで0.194 mm。変更後は違反なし |

## 影響

| 反映先 | 変える内容 | 状態 |
| --- | --- | --- |
| [Tail仕様](../../specifications/tail_control_board_spec.md) v1.5 | §1.1、§8.5 | 反映済み |
| [Hard](https://github.com/wasa-birdman-43rd/Hard/pull/12) | `Tail/` の基板データ | 反映済み |

## 未決定のこと

なし。

## 見直す条件

試作で、USBコネクタのはんだ付けに不良が出るとき。
