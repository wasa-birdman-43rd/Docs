---
type: decision
template_version: 1
id: 2026-11-30_tail-ics-rx-lvc1g97
title: ICSの受信側をシュミット入力のSN74LVC1G97DBVRにする
date: 2026-11-30
updated: 2026-12-23
status: 採用
targets: [tail]
decided_by: masakinumata
supersedes: [2026-11-29_tail-ics-rx-lvc1g125]
superseded_by: []
summary: 受信側U4をSN74LVC1G97DBVRに変え、緩やかなSIOの波形をヒステリシスで受ける
---

# ICSの受信側をシュミット入力のSN74LVC1G97DBVRにする

## 決定事項

| ID | 決定 | 適用範囲 |
| --- | --- | --- |
| DEC-01 | 受信側U4をSN74LVC1G97DBVR（SOT-23-6）へ切り替える方針。送信側U10はTXU0101DBVR。R9の5V_ICSへの2.2 kΩプルアップを使う。 | Tail |
| DEC-02 | U4を `ICS_RX = ICS_SIG OR ICS_EN` に配線する。受信中はSIOをESP32へ渡し、送信中はESP32のRXをHIGHに保持する。ピン配線、デカップリング、実機確認項目は [テール現行仕様](../../specifications/tail_control_board_spec.md#83-ics変換回路) に記載。 | Tail |

## 背景

判断ログの「2026-11-30 — テールのICS受信側にシュミット入力を採用」から移した。

## 選択肢

| 案 | 利点 | 欠点 | 結果 |
| --- | --- | --- | --- |
| SN74LVC1G97DBVR | シュミット入力で、緩やかな立上りを受けられる | 未確認（当時の記録に無い） | 採用 |
| SN74LVC1G125DBVRのまま、プルアップを小さくする | 立上りが速くなる | サーボと送信ICがLOWを駆動するときの負荷が増える | 不採用 |

## 判断理由

| 理由 | 根拠の種類 | 根拠 |
| --- | --- | --- |
| 旧受信ICの10 ns/V条件はSIOが抵抗だけで立ち上がる場合に総容量の影響を受ける。抵抗を小さくするとサーボと送信ICがLowを駆動するときの負荷が増えるため、受信側のヒステリシスで対応する。 | 資料 | SN74LVC1G125の推奨動作条件 |

## 影響

| 反映先 | 変える内容 | 状態 |
| --- | --- | --- |
| Tail仕様 §8 | 決定の内容を書く | 反映済み |

## 未決定のこと

状態は設計方針の記録。KiCad原本・PCBへの反映、ERC、実ハーネスでの2台確認は今後の作業。

## 見直す条件

なし
