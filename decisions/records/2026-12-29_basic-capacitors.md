---
type: decision
template_version: 1
id: 2026-12-29_basic-capacitors
title: CockpitとTailのコンデンサ3種類をJLCPCBの基本部品に替える
date: 2026-12-29
updated: 2026-12-29
status: 採用
targets: [cockpit, tail]
decided_by: masakinumata
supersedes: []
superseded_by: []
summary: 10 µF 0805、1 µF 0603、10 µF 1206を、段取り費がかからないJLCPCBの基本部品に替える
---

# CockpitとTailのコンデンサ3種類をJLCPCBの基本部品に替える

## 決定事項

| ID | 決定 | 適用範囲 |
| --- | --- | --- |
| DEC-01 | 10 µF 0805を、C1713（16 V、X5R）からC15850（Samsung CL21A106KAYNNNE、25 V、X5R）に替える | Cockpit、Tail |
| DEC-02 | 1 µF 0603を、C1592（16 V、X5R）からC15849（Samsung CL10A105KB8NNNC、50 V、X5R）に替える | Cockpit、Tail |
| DEC-03 | 10 µF 1206を、C14860（25 V、X7R）からC13585（Samsung CL31A106KBHNNNE、50 V、X5R）に替える | Cockpit、Tail |

対象の参照番号：

| 部品 | Tail | Cockpit |
| --- | --- | --- |
| 10 µF 0805 | C201、C206、C207、C211、C504、C505、C516 | C201、C206、C207、C211、C504、C505、C701、C702 |
| 1 µF 0603 | C508、C514 | C508、C514、C601、C641、C642 |
| 10 µF 1206 | C502、C515 | C502 |

## 背景

JLCPCBの実装では、特殊部品（Extended）1種類ごとに段取り費がかかる。発注の費用を下げるため、同じ大きさと容量の基本部品（Basic）があるものを替える。

## 選択肢

| 案 | 利点 | 欠点 | 結果 |
| --- | --- | --- | --- |
| 3種類を基本部品に替える | 段取り費が減る。耐圧が上がる | 1206の温度特性がX7RからX5Rに変わる | 採用 |
| 今の部品のまま | 変更がない | 段取り費がかかる | 不採用 |

## 判断理由

| 理由 | 根拠の種類 | 根拠 |
| --- | --- | --- |
| 段取り費が、基板1種類の注文につき約9ドル減る | 計算 | 1種類3.07ドル（[JLCPCBの実装費](https://jlcpcb.com/help/article/pcb-assembly-price)、2026-12-29に確認）×3種類 |
| 3種類とも基本部品で、在庫が多い | 資料 | JLCPCBの部品検索（2026-12-29）。在庫は約938万、約1138万、約359万個 |

## 影響

| 反映先 | 変える内容 | 状態 |
| --- | --- | --- |
| [Cockpit仕様](../../specifications/cockpit_control_board_spec.md) v1.13 | §8のLCSC品番 | 反映済み |
| [Hard](https://github.com/wasa-birdman-43rd/Hard/pull/13) | 回路図と基板のLCSC品番（`221e531`） | 反映済み |

## 未決定のこと

- 直流電圧をかけたときの実効容量は、前の部品と比べていない（未確認）。

## 見直す条件

試作で、電源のリップルか負荷変動での電圧の揺れが、仕様を満たさなかったとき。
