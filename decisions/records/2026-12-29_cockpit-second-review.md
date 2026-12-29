---
type: decision
template_version: 1
id: 2026-12-29_cockpit-second-review
title: Cockpitの再レビューを受けて、USBのランドと実装データを直す
date: 2026-12-29
updated: 2026-12-29
status: 採用
targets: [cockpit]
decided_by: masakinumata
supersedes: []
superseded_by: []
summary: USB201のGNDランドを0.06 mm短くして穴との間隔を確保し、手実装品と取付穴を座標ファイルから外す
---

# Cockpitの再レビューを受けて、USBのランドと実装データを直す

## 決定事項

| ID | 決定 | 適用範囲 |
| --- | --- | --- |
| DEC-01 | USB201のGNDランド（A1・B12、A12・B1）を、位置決め穴の側だけ0.06 mm短くする | Cockpit |
| DEC-02 | D202とD203を0.07 mm動かし、D201との間を広げる | Cockpit |
| DEC-03 | 手実装品と取付穴を、KiCadで「位置ファイルから除外」にする | Cockpit |

回路、部品、定数は変えない。変更は [Hardの変更](https://github.com/wasa-birdman-43rd/Hard/pull/11) にある。SCLKの層変更点の近くには、GNDビアを1個足した。

## 背景

基板 `0568b0e` を外部のAIで再レビューした。指摘を基板データと資料で確かめ、基板だけで直せるものを直した。突入電流の対策（C518の未実装）は、[別の記録](2026-12-29_cockpit-inrush.md) に分けた。

## 選択肢

| 案 | 利点 | 欠点 | 結果 |
| --- | --- | --- | --- |
| ランドを0.06 mm短くする | 基板の規則0.25 mmを満たす | メーカー推奨のランド（1.15 mm）と少し違う | 採用 |
| 推奨のまま、工場に個別に確認する | 推奨のランドと同じ | 間隔が0.194 mmのまま残る | 不採用 |

## 判断理由

| 理由 | 根拠の種類 | 根拠 |
| --- | --- | --- |
| 位置決め穴とランドが近い | 計算 | KiCadのDRCで0.194 mm。変更後は違反なし |
| D201とD202の間が狭い | 計算 | 中心の間隔が1.29 mmから1.36 mmになる |
| 座標ファイルに実装しない部品が混ざる | 計算 | 除外後の座標ファイルは166点で、当時のPCBAの点数と一致した。C518を未実装にした後は165点 |

## 影響

| 反映先 | 変える内容 | 状態 |
| --- | --- | --- |
| [Cockpit仕様](../../specifications/cockpit_control_board_spec.md) v1.10 | §8.13のランド、§15.2の座標ファイル | 反映済み |
| [Hard](https://github.com/wasa-birdman-43rd/Hard/pull/11) | Cockpitの基板データと、位置ファイルの設定 | 反映済み |

## 未決定のこと

なし。Tailの同じUSBコネクタも、同じ日に直すと決めた（[Tailの記録](2026-12-29_tail-usb-land.md)）。

## 見直す条件

試作で、USBコネクタのはんだ付けに不良が出るとき。
