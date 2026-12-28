---
type: decision
template_version: 1
id: 2026-12-28_tail-pre-order-fixes
title: Tailの発注前にサーボ枝のPTCを7 A品へ替え、コンデンサを2個足す
date: 2026-12-28
updated: 2026-12-28
status: 採用
targets: [tail]
decided_by: masakinumata
supersedes: []
superseded_by: []
summary: F401・F402を保持7 A品へ替え、U204の出力に100 µF、SW501のENに100 nFを足す
---

# Tailの発注前にサーボ枝のPTCを7 A品へ替え、コンデンサを2個足す

## 決定事項

| ID | 決定 | 適用範囲 |
| --- | --- | --- |
| DEC-01 | F401・F402を、BSMD2920-500-24V（C20539727、保持5 A）からBSMD2920L-700-24V（C48579159、保持7 A）へ替える。ランドは変えない | Tail |
| DEC-02 | VDD_USBとGNDの間に、C212 100 µF（UCD1E101MCL1GS、C250945）を足す | Tail |
| DEC-03 | SW501のENとGNDの間に、C520 100 nF（C14663）を足す | Tail |
| DEC-04 | 既存の部品と配線は、位置も幅も変えない | この変更 |

## 背景

2026-12-23に実回路を読んで見つけた問題のうち、[Tail仕様 §17.2のOPEN-13、OPEN-17、OPEN-19](../../specifications/tail_control_board_spec.md#172-発注前の修正で決まった項目) への対処である。Tailは2026-12-28の時点で未発注なので、基板を直せる。

## 選択肢

| 案 | 利点 | 欠点 | 結果 |
| --- | --- | --- | --- |
| PTCを保持7 A品にする | 60 °Cの保持電流が4.80 Aで、想定の最大3.9 A（12.6 Vでは約4.4 A）を上回る | 70 °Cでは4.00 Aで、12.6 Vのときの約4.4 Aに足りない | 採用 |
| PTCを保持12 A品（BSMD2920L-1200-24V）にする | 60 °Cの保持電流が8.75 A | 動作電流が24 Aで、定格3 AのXA端子と電線をほとんど守れない | 不採用 |
| PTCを保持5 A品のままにする | 変更が要らない | 60 °Cの保持電流が3.32 Aで、想定の最大電流に足りない | 不採用 |
| コンデンサ2個を基板に載せる | 手直しが要らない | 部品が2個増える | 採用 |
| コンデンサは後から手はんだで足す | 基板を変えずに発注できる | 手直しが要る | 不採用 |

## 判断理由

| 理由 | 根拠の種類 | 根拠 |
| --- | --- | --- |
| 5 A品は、機内が60 °Cになると想定の最大電流に足りない | 資料 | [BSMD2920シリーズ](https://atta.szlcsc.com/upload/public/pdf/source/20251202/2D140583C18301D4DC4BE1CDCD5E0A54.pdf)とBSMD2920Lシリーズの温度低減表 |
| 7 A品は今のランドに載る | 資料 | 推奨ランドはパッド幅2.00 mm、間隔4.60 mm、長さ5.30 mm。実回路は1.925 mm、4.85 mm、5.45 mm |
| 7 A品はJLCで実装できる | 資料 | JLCPCBの部品検索で在庫9,844個（2026-12-28） |
| 接点が約20 ms離れても、ENが保たれる | 計算 | 100 nFとR505 100 kΩの放電（[Tail仕様 §1.2](../../specifications/tail_control_board_spec.md#12-実回路で見つかった注意点)） |
| AMS1117は22 µFのタンタルで安定が保証されている | 資料 | 100 µFの電解で安定するかは未確認。[Tail仕様 §16のVER-214](../../specifications/tail_control_board_spec.md#16-検証項目) で確かめる |

## 影響

| 反映先 | 変える内容 | 状態 |
| --- | --- | --- |
| Hard `feature/Tail` | [Pull Request 4](https://github.com/wasa-birdman-43rd/Hard/pull/4)。マージ後のコミットは [`5c918a6`](https://github.com/wasa-birdman-43rd/Hard/tree/5c918a67233aaf6ed9daeea6f82266868e297959/Tail) | 反映済み |
| [Tail仕様](../../specifications/tail_control_board_spec.md) v1.2 | 部品、注意点、未確定事項 | 反映済み |
| JLC用のBOM・CPL・ガーバー | `5c918a6` から出し直す | 未反映 |

## 未決定のこと

- 発注の枚数と実装の枚数。
- 7 A品でも、XA端子は守れない。[Tail仕様 §16のVER-303、VER-313](../../specifications/tail_control_board_spec.md#16-検証項目) で確かめる。
- Cockpitで参照番号をどう振るか。[Cockpit仕様](../../specifications/cockpit_control_board_spec.md) はC520を100 µF、C521を100 nFとしているが、TailではC520が100 nF、C212が100 µFである。`5c918a6` から複製すると、同じ役割の部品が重なる。

## 見直す条件

[Tail仕様 §16のVER-214、VER-215、VER-303、VER-313](../../specifications/tail_control_board_spec.md#16-検証項目) のどれかが不合格になったとき。機内の温度が60 °Cを超えると分かったとき。
