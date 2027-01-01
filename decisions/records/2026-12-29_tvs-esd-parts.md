---
type: decision
template_version: 1
id: 2026-12-29_tvs-esd-parts
title: 電源のTVSをSMBJ13Aに替え、ESD保護をESD441に統一する
date: 2026-12-29
updated: 2027-01-01
status: 採用
targets: [cockpit, tail]
decided_by: 電装班
supersedes: []
superseded_by: []
summary: 費用を下げるため、電源のTVSを準基本部品のSMBJ13Aに替え、ESD321をESD441に統一する
---

# 電源のTVSをSMBJ13Aに替え、ESD保護をESD441に統一する

## 決定事項

| ID | 決定 | 適用範囲 |
| --- | --- | --- |
| DEC-01 | 電源のTVSを、SMBJ14A（C315990）からSMBJ13A（C19077567、準基本部品）に替える | Tail D401・D403・D501、Cockpit D501 |
| DEC-02 | ESD321DPYR（C2868952）を使う場所を、ESD441DPYR（C53161160）に統一する（[2027-01-01に、在庫不足のため変更](2027-01-01_esd-stock.md)） | Tail D201・D202、Cockpit D201・D202・D611・D621・D631・D632・D701〜D704 |

## 背景

[部品4種類の変更](2026-12-29_cheaper-parts.md)に続き、残りの特殊部品をJLCPCBの基本部品・準基本部品（約1,600品目）と突き合わせた。フットプリントを変えずに替えられるものを選んだ。

## 選択肢

| 案 | 利点 | 欠点 | 結果 |
| --- | --- | --- | --- |
| 2件を替える | 2枚実装で、Tailが約1,100円、Cockpitが約1,150円下がる（計算） | ESD保護のクランプ電圧が上がる。TVSのVRWMの余裕が減る | 採用 |
| CANのESD保護をH24VNT2B（C20615827）に替える | 2枚実装で約580円下がる（計算） | クランプ電圧が55 Vで、CANトランシーバの耐圧±58 Vに近い | 不採用 |
| FB501をGZ2012D101TF（C1015）に替える | 約510円下がる（計算） | 定格電流が4 Aから0.8 Aに下がる。電池接続時の突入電流が通る | 不採用 |
| Tailの10 mΩのシャントを5 mΩに統一する | 約500円下がる（計算） | 電流の分解能が半分になる。Cockpitと設定が変わる | 不採用 |
| 今の部品のまま | 変更がない | 費用が下がらない | 不採用 |

## 判断理由

| 理由 | 根拠の種類 | 根拠 |
| --- | --- | --- |
| SMBJ13Aは使う電圧で導通しない | 資料 | データシートのVRWM 13 V、降伏電圧の最小14.4 V。Tailの満充電は12.6 V、Cockpitは8.4 V |
| Q501の保護に余裕がある | 計算 | SMBJ13Aのクランプ電圧21.5 V（27.91 A）に対し、Q501のVGSSは±25 V。余裕は3.5 V（SMBJ14Aでは1.8 V） |
| ESD441はESD321の場所で使える | 資料 | 同じDPYパッケージの片方向品。VRWM 5.5 V、容量の代表値1 pF、リークの最大50 nA（5.5 V） |
| ESD保護は少し弱くなる | 資料 | 6 A（8/20 µs）でのクランプ電圧の代表値は、ESD321の6.3 Vに対してESD441は8.6 V |

## 影響

| 反映先 | 変える内容 | 状態 |
| --- | --- | --- |
| [Cockpit仕様](../../specifications/cockpit_control_board_spec.md) v1.15 | §4、§5、§8、§15 | 反映済み |
| [Tail仕様](../../specifications/tail_control_board_spec.md) v1.8 | §5、§8.5、§15 | 反映済み |
| [Hard](https://github.com/wasa-birdman-43rd/Hard/pull/15) | 回路図と基板の品番（`0d1bfbe`） | 反映済み |

## 未決定のこと

なし

## 見直す条件

- ESDの後に、USB、microSD、アナログ入力の故障が起きたとき。
- 電池の最大電圧が13 Vを超える構成にするとき。
