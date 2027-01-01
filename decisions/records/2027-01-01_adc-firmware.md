---
type: decision
template_version: 1
id: 2027-01-01_adc-firmware
title: CockpitのADCの読み方を、安全の確認を減らさない範囲で簡単にする
date: 2027-01-01
updated: 2027-01-01
status: 提案
targets: [cockpit]
decided_by: 未決定
supersedes: []
superseded_by: []
summary: 1 msの周期をFreeRTOSのtickで作り、起動時だけの確認（固定パターン、BOR、50周期の自己診断）をやめて、運転中に毎周期行う検査で兼ねる案
---

# CockpitのADCの読み方を、安全の確認を減らさない範囲で簡単にする

## 決定事項

次の4つは案で、まだ決まっていない。[Src PR #17](https://github.com/wasa-birdman-43rd/Src/pull/17) は、この案の形で作った。

| ID | 決定 | 適用範囲 |
| --- | --- | --- |
| DEC-01 | 1 msの周期は、GPTimerの割込みではなく、FreeRTOSのtick（1 ms）で作る | Cockpit |
| DEC-02 | 初期化で、固定パターン（FIX_PAT）の確認を行わない | Cockpit |
| DEC-03 | 初期化で、リセットの後のBOR＝1の確認と、起動直後のSYSTEM_STATUSの記録を行わない | Cockpit |
| DEC-04 | 設定の読み戻し、CALの完了の確認、自己診断50周期を、初期化の中で別に行わず、運転中の検査で兼ねる。SYSTEM_STATUSと設定レジスタ7個を1 msに1個ずつ読み、8 msで一巡する | Cockpit |

## 背景

Cockpit仕様の§8.6〜§8.8は、起動時の確認と、運転中の検査の両方を求めている。実装してみると、起動時の確認の多くは、運転中に毎周期行う検査と同じものだった。処理を複雑にしない方針に合わせ、重なるものを1つにした。

## 選択肢

| 案 | 利点 | 欠点 | 結果 |
| --- | --- | --- | --- |
| (a) 上の4つのとおりに簡単にする | 起動時だけに通る処理が無くなり、試験しやすい | 1 msの周期が、コア0の遅れの影響を受ける。リセットが効いたかを直接は確かめない | 検討中 |
| (b) 仕様書のとおりに作る | 周期を作る部分が、コア1だけで済む。異常の理由を細かく記録できる | 処理と、故障したときの分岐が増える。FIX_PATの間のフレームの形式は、データシートに無い | 検討中 |

## 判断理由

| 理由 | 根拠の種類 | 根拠 |
| --- | --- | --- |
| DEC-01：操舵制御とCAN送信も同じtickで動く。tickが止まれば、ADCだけをGPTimerで動かしても操舵はできない | 資料 | ESP-IDF v5.5.3の [port_systick.c](https://github.com/espressif/esp-idf/blob/v5.5.3/components/freertos/port_systick.c) |
| DEC-01：周期がずれても、変化率は実際の経過時間で割るので、判定は変わらない | 資料 | [入力異常の比べ方](2026-12-31_input-fault-compare.md) |
| DEC-02：通信の誤りは、毎フレームのCRCとチャネルIDで見つかる | 資料 | [Cockpit仕様](../../specifications/cockpit_control_board_spec.md) §8.6の表 |
| DEC-03：リセットが効かなくても、その後に全部の設定を書き、読み戻して確かめる | 方針 | 同§8.8 |
| DEC-04：異常が50 ms続けて無いことを確かめるまで、操縦桿の値は使われない。起動時の自己診断50周期と同じ長さになる | 計算 | 8 ms × 6巡 ＝ 48 ms。[ADC異常の解除](2026-12-31_adc-fault-release.md) |

- DEC-01の欠点：tickを数えてタスクを起こすのはコア0なので、コア0で割込みを止める処理が長引くと、1 msの周期も遅れる。記録を加えるときに、コア1の周期の最大を測って確かめる。
- 仕様書の§8.7は、`spi_device_polling_start` にも1 tickの時間切れを付けるとしている。ESP-IDF v5.5.3はこの関数に `portMAX_DELAY` しか認めないので、時間切れは `spi_device_polling_end` だけに付けた。SPI2はADC専用で、初めに占有しておくので、始める側で待つことは無い。

## 影響

| 反映先 | 変える内容 | 状態 |
| --- | --- | --- |
| [Cockpit仕様](../../specifications/cockpit_control_board_spec.md) v1.30 | §8.7、§8.8、§12.2、§12.4の本文を、この案に合わせて直す。今は、案へのリンクだけを書いた | 未反映 |
| Src | [PR #17](https://github.com/wasa-birdman-43rd/Src/pull/17)（マージ前）で、案の形に作った。(b)にするなら、ADCの部品と周期を作り直す | 未反映 |

## 未決定のこと

- 採用するか。電装班で決める
- 実機のADCで、設定と読み戻しがこの手順で通るか（未確認。Cockpit仕様§16のADCの試験で確かめる）

## 見直す条件

- 実機で、1 msの周期が乱れて入力異常の候補が立つとき
- リセットが効かないことが原因の異常が見つかったとき
