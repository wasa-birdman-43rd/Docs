---
type: decision
template_version: 1
id: 2027-01-01_pilot-display-app
title: パイロット用のスマホと、表示アプリの作り方
date: 2027-01-01
updated: 2027-01-01
status: 提案
targets: [measurement, system]
decided_by: 未決定
supersedes: []
superseded_by: []
summary: 専用のAndroidスマホを使い、HTMLで作った画面をCapacitorで包んだアプリにする案
---

# パイロット用のスマホと、表示アプリの作り方

## 決定事項

どれも提案で、決まっていない。

| ID | 決定 | 適用範囲 |
| --- | --- | --- |
| DEC-01 | パイロット用に、専用のAndroidスマホを1台用意する。機種は未定 | 機体 |
| DEC-02 | 画面と判断はHTMLとJavaScriptで作り、飛行用はCapacitorで包んでアプリにする | スマホのアプリ |
| DEC-03 | アプリは、PCからUSBで入れる（adb） | 配布 |
| DEC-04 | アプリのコードは、計測基板のファームウェアと同じSrcに置く | Src |

## 背景

計測基板とスマホをBLEでつなぐことは決まったが（[2026-12-31](2026-12-31_measurement-board.md)）、スマホの機種とアプリの作り方は決まっていない。画面の草案は [パイロット用のスマホ表示アプリ](../../specifications/pilot_display.md) にある。

## 選択肢

| 案 | 利点 | 欠点 | 結果 |
| --- | --- | --- | --- |
| Android＋Capacitor | 草案の画面をそのまま使える。BLEをアプリから直接使え、触らずに再接続できる。UM-centerと同じくHTMLで作れる | 再接続の処理を自分で書く。10 Hzでの動作は未確認 | 検討中 |
| Android＋Kotlin | OSの自動再接続が使える。無駄が少ない | 画面を作り直す。班に書ける人がいるか未確認 | 検討中 |
| AndroidのChromeで開くだけ | 作るものが一番少ない | 読み直すと、相手を選び直す操作が要る。飛行中にはできない。机の上の試験には使える | 検討中 |
| iPhone | 班に持っている人が多い可能性がある（未確認） | SafariはBLEを使えず、アプリが要る。無料の開発者登録では7日で切れる。Macが要る | 検討中 |

## 判断理由

| 理由 | 根拠の種類 | 根拠 |
| --- | --- | --- |
| iPhoneのSafariとAndroidのWebViewは、ページからBLEを使えない | 資料 | [MDNの互換データ v8.1.14](https://registry.npmjs.org/@mdn/browser-compat-data/-/browser-compat-data-8.1.14.tgz)（2026-12-17） |
| ChromeのページはBLEの相手を覚えず、読み直すと選び直しになる | 推定 | [仕様](https://raw.githubusercontent.com/WebBluetoothCG/web-bluetooth/main/index.bs) と、覚える機能が既定で無効なこと。実機では試していない |
| CapacitorのBLEの部品が保守されている | 資料 | [@capacitor-community/bluetooth-le](https://registry.npmjs.org/@capacitor-community%2fbluetooth-le) 9.0.0（2026-12-16） |
| 無料の登録で入れたiPhoneのアプリは7日で切れる | 資料 | [Appleの比較表](https://developer.apple.com/support/compare-memberships/) |
| adbで入れるアプリは、2026年9月に一部の地域で始まり2027年に広がるAndroidの開発者確認の対象外 | 資料 | [AndroidのFAQ](https://developer.android.com/developer-verification/guides/faq) |
| 個人のスマホを使うと、通知や着信が割り込む | 推定 | 専用機なら、アカウントを入れずに画面を固定できる |

## 影響

| 反映先 | 変える内容 | 状態 |
| --- | --- | --- |
| [表示アプリの草案](../../specifications/pilot_display.md) | §9を決定に書き直す | 未反映 |
| Src | Capacitorの組み込み、BLEの受信 | 未反映 |
| 予算 | スマホを買うなら計上する | 未反映 |

## 未決定のこと

- スマホの機種、買うか借りるか
- 予備のスマホを用意するか

## 見直す条件

- 大会の規定で、スマホの搭載や測位の使用が制限されると分かったとき
- Capacitorで、受信の遅れや途切れが出たとき
