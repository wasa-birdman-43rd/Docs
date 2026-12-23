---
type: decision
template_version: 1
id: 2026-12-18_cockpit-reverse-protection
title: Cockpitの逆接保護をPMOSとSMBJ14Aにする
date: 2026-12-18
updated: 2026-12-23
status: 採用
targets: [cockpit]
decided_by: masakinumata
supersedes: []
superseded_by: []
summary: 逆接保護はPMOS（DMP3056L-7）とSMBJ14A。ハーネスヒューズは推奨のままとする
---

# Cockpitの逆接保護をPMOSとSMBJ14Aにする

## 決定事項

| ID | 決定 | 適用範囲 |
| --- | --- | --- |
| DEC-01 | 逆接保護はPMOS（DMP3056L-7）＋SMBJ14Aとする。 | Cockpit |
| DEC-02 | 入力の並びはPTC（1812L150/24MR）→ PMOS → TVS → シャント。 | Cockpit |
| DEC-03 | Tailはサーボの大電流経路に直列素子を入れない方針のまま（運用で対策）。 | Tail |
| DEC-04 | 電池直近のハーネスヒューズは推奨のままとする。定格は電池とハーネスの仕様で決める。基板上のPTCのImax 20 Aは、LiPoの短絡電流を下回り得るため。 | Cockpit、ハーネス |

## 背景

判断ログの「2026-12-18 — Cockpit設計仕様v1.1の確定（電源保護・外付けADC・診断記録・GPIO）」から移した。「本人が決めたこと」と記録されている。

## 選択肢

| 案 | 利点 | 欠点 | 結果 |
| --- | --- | --- | --- |
| PTC、PMOS、TVS、シャントの順に並べる | 逆接してもTVSが電池を短絡しない | 未確認（当時の記録に無い） | 採用 |

## 判断理由

| 理由 | 根拠の種類 | 根拠 |
| --- | --- | --- |
| TVSをPMOSより下流に置くので、逆接してもTVSが電池を短絡しない。 | 方針 | なし |
| 基板上のPTCのImax 20 Aは、LiPoの短絡電流を下回り得る。 | 資料 | 1812L150/24MRのデータシート |

## 影響

| 反映先 | 変える内容 | 状態 |
| --- | --- | --- |
| Cockpit仕様 §5 | 決定の内容を書く | 反映済み |

## 未決定のこと

なし

## 見直す条件

なし
