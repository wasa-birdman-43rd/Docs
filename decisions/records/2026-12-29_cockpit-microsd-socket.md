---
type: decision
template_version: 1
id: 2026-12-29_cockpit-microsd-socket
title: CockpitのmicroSDソケットをHirose DM3D-SFに変える
date: 2026-12-29
updated: 2026-12-29
status: 採用
targets: [cockpit]
decided_by: masakinumata
supersedes: []
superseded_by: []
summary: 手はんだしやすく、同じフットプリントに載る代替品があるので、J701をMolex 104031-0811からHirose DM3D-SFに変える
---

# CockpitのmicroSDソケットをHirose DM3D-SFに変える

## 決定事項

| ID | 決定 | 適用範囲 |
| --- | --- | --- |
| DEC-01 | J701を、Molex 104031-0811からHirose DM3D-SFに変える | Cockpit |

次の2つは、この決定に合わせて設計で決めた。

- 代替品はAmphenol 1140084168（114-00841-68）とする。
- データシートが配線を禁じているソケットの下の2か所を、フットプリントの銅箔禁止領域にする。

B面に手実装すること、差込口の向き、端子の接続は変えない。

## 背景

[microSDを載せる決定](2026-12-18_cockpit-microsd.md) では、ソケットだけをB面に手実装することにした。両面実装は費用が高く、JLCでは実装しない。Molex 104031-0811は推奨パッドのすき間が0.25 mmと狭く、手はんだではんだブリッジが起きやすい。そこで、手はんだしやすく、DigiKeyに在庫が多いか、同じフットプリントに載る代替品がある品を探した。

## 選択肢

| 案 | 利点 | 欠点 | 結果 |
| --- | --- | --- | --- |
| Hirose DM3D-SF | パッドのすき間0.40 mm、長さ1.75 mm。Amphenol 1140084168が同じパッドに載る | ソケットの下に、配線できない場所が2か所できる | 採用 |
| Molex 104031-0811のまま | LCSCの在庫が多く、安い（34,138個、約0.67ドル） | パッドのすき間0.25 mm、長さ1.10 mm。同じフットプリントの代替品を確認できていない | 不採用 |
| Hirose DM3AT-SF-PEJM5（Push-Push） | パッドのすき間0.40 mm | 約14 × 16 mmと大きい。ばねで排出する方式なので、振動・衝撃でカードが飛び出すおそれがある | 不採用 |

## 判断理由

| 理由 | 根拠の種類 | 根拠 |
| --- | --- | --- |
| パッドのすき間が広く、手はんだでブリッジが起きにくい | 資料 | 推奨パッドの寸法。DM3D-SFは1.1 mm間隔で幅0.70 mm、104031-0811は1.1 mm間隔で幅0.85 mm（[DM3シリーズのデータシート](https://datasheet.lcsc.com/datasheet/pdf/52d96e127ec24b3566a170749ddf315c.pdf) 9ページ、[Molexの図面](https://www.molex.com/pdm_docs/sd/1040310811_sd.pdf)） |
| 片方が欠品しても、もう片方で作れる | 資料 | DM3D-SFと [Amphenolの図面](https://datasheet.lcsc.com/datasheet/pdf/e89f73f005f0deb73cfcb5fe6067c6dd.pdf) で、推奨パッドの寸法、端子の並び、外形、高さが同じ |
| 部品を入手できる | 資料 | 2026-12-29のLCSC在庫は、DM3D-SF（C719027）が4,188個、1140084168（C3195424）が2,112個。DigiKeyは、検索結果に出た日付の無い値で、DM3D-SFが約9,600〜23,800個、1140084168が約48,000個 |

## 影響

| 反映先 | 変える内容 | 状態 |
| --- | --- | --- |
| [Cockpit仕様](../../specifications/cockpit_control_board_spec.md) v1.7 | J701の品番、代替品、銅箔禁止領域、在庫 | 反映済み |
| Hard（Cockpitの回路図、PCBの仮配置） | J701の品番とフットプリント。[Hardの変更](https://github.com/wasa-birdman-43rd/Hard/pull/7) のマージで反映する | 未反映 |

## 未決定のこと

- DigiKeyの現在の在庫は未確認。発注の直前に確かめる。
- ケースに付けたままカードを抜き差しできるかは未確認。

## 見直す条件

DM3D-SFとAmphenol 1140084168の両方を入手できないとき。
