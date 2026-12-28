---
type: decision
template_version: 1
id: 2026-12-28_cockpit-ref-numbers
title: Cockpitのコンデンサの参照番号をTailに合わせ、複製元を5c918a6にする
date: 2026-12-28
updated: 2026-12-28
status: 採用
targets: [cockpit]
decided_by: masakinumata
supersedes: []
superseded_by: []
summary: USB LDO出力の100 µFをC212、ENの100 nFをC520とし、CockpitのKiCadはTailの5c918a6から複製する。回路と定数は変えない
---

# Cockpitのコンデンサの参照番号をTailに合わせ、複製元を5c918a6にする

## 決定事項

| ID | 決定 | 適用範囲 |
| --- | --- | --- |
| DEC-01 | USB LDO（U204）の出力の100 µFを、C520からC212に変える | Cockpit |
| DEC-02 | ENの100 nFを、C521からC520に変える。C521は欠番とする | Cockpit |
| DEC-03 | CockpitのKiCadの複製元を、Tailの `59cfcb4` から `5c918a6` に変える | Cockpit |

回路、定数、品番は変えない。2026-12-18の記録（[Cockpit仕様v1.1の確定](2026-12-18_cockpit-spec-v1-1.md) のDEC-04、DEC-05など）にあるC520とC521は旧番号なので、上のとおり読み替える。

## 背景

Cockpit仕様は、Tailに無かった2個のコンデンサをC520、C521として追加することにしていた。その後、[Tailの発注前の修正](2026-12-28_tail-pre-order-fixes.md) で、同じ役割の部品がTailにもC212、C520として入った。Cockpit仕様の番号のまま `5c918a6` から複製すると、同じ役割の部品が重なり、C520の値も食い違う。CockpitのKiCadはまだ作っていない。

## 選択肢

| 案 | 利点 | 欠点 | 結果 |
| --- | --- | --- | --- |
| Cockpit仕様をTailの番号に合わせる | 複製した部品をそのまま使え、BOMをTailと突き合わせられる | 過去の記録の番号を読み替える必要がある | 採用 |
| Tailの番号をCockpit仕様に合わせる | Cockpitの過去の記録をそのまま読める | 発注前の検査を終えたTailの回路図とPCBを、もう一度変えることになる | 不採用 |
| 複製元を `59cfcb4` のままにする | 仕様の番号を変えずに済む | 6品目の差し替えと2個の追加を、もう一度手で行うことになる | 不採用 |

## 判断理由

| 理由 | 根拠の種類 | 根拠 |
| --- | --- | --- |
| Tailと同じ回路の部品は、同じ参照番号にする決まりである | 方針 | [Cockpit仕様 §2.2](../../specifications/cockpit_control_board_spec.md#22-回路図シート構成とtailとの差分) |
| 複製元を変えても、ほかの部品には影響しない | 資料 | Hardの `59cfcb4` と `5c918a6` の回路図の部品を比べた。違いは、差し替え済みの6品目、F401・F402（Cockpitでは削除）、C212とC520の追加だけ |

## 影響

| 反映先 | 変える内容 | 状態 |
| --- | --- | --- |
| [Cockpit仕様](../../specifications/cockpit_control_board_spec.md) v1.5 | 参照番号、複製元、Tailとの差分表 | 反映済み |
| [回路図照合](../../specifications/schematic_review.md)、README | 複製元のコミット | 反映済み |
| Hard（Cockpitの回路図・PCB） | `db9ee20` から複製して作る（下の追記） | 未反映 |

2026-12-28追記：Tailの回路図のERCエラーを直したので、複製元は `db9ee20` とする（[Hardの変更](https://github.com/wasa-birdman-43rd/Hard/pull/5)）。部品、ネットの接続、PCBは `5c918a6` と同じで、決定の内容は変わらない。

## 未決定のこと

なし

## 見直す条件

Tailの回路図をさらに変えたとき。複製元と差分表を見直す。
