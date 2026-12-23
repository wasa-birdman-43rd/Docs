---
type: decision
template_version: 1
id: 2026-12-23_firmware-esp-idf
title: ファームウェアの開発環境をESP-IDFに決定
date: 2026-12-23
updated: 2026-12-23
status: 採用
targets: [cockpit, tail]
decided_by: masakinumata
supersedes: []
superseded_by: []
summary: CockpitとTailのファームウェアは、PlatformIOとESP-IDF v5.5.3で開発し、Srcで管理する
---

# ファームウェアの開発環境をESP-IDFに決定

## 決定事項

| ID | 決定 | 適用範囲 |
| --- | --- | --- |
| DEC-01 | PlatformIOとESP-IDF v5.5.3（`espressif32@6.13.0`）を使う | Cockpit、Tail |
| DEC-02 | コードは [Src](https://github.com/wasa-birdman-43rd/Src) で管理する | Cockpit、Tail |

## 背景

Cockpit仕様 v1.1では、開発環境が「pioarduinoかESP-IDF」のまま未決定で、Tailをそろえるかも決まっていなかった。Srcの初期構成（[Src PR #1](https://github.com/wasa-birdman-43rd/Src/pull/1)）を作るため、どちらかに決める必要があった。PR #1のマージで決定した。

## 選択肢

| 案 | 利点 | 欠点 | 結果 |
| --- | --- | --- | --- |
| ESP-IDF | sdkconfigをすべて設定できる。仕様書が前提にしているドライバをそのまま使える | Arduinoのライブラリはそのままでは使えない | 採用 |
| pioarduino | sdkconfigを変えられる。Arduinoのライブラリも使える | 仕様書のSPI、CAN、microSDの記述はESP-IDFのドライバが前提で、Arduinoの層を使う利点が小さい | 不採用 |
| Arduino-ESP32のプリコンパイル版 | 導入が簡単 | coredumpやFatFsのバッファ配置などを設定できない | 不採用 |

## 判断理由

| 理由 | 根拠の種類 | 根拠 |
| --- | --- | --- |
| coredump、ログレベル、FatFsのバッファ配置をsdkconfigで設定する必要がある | 方針 | [Cockpit仕様 §12.1](../../specifications/cockpit_control_board_spec.md#121-開発環境) |
| 仕様書のSPI、CAN、microSDの記述がESP-IDFのドライバを前提にしている | 資料 | [Cockpit仕様 §8.7](../../specifications/cockpit_control_board_spec.md#87-サンプリングとspi) |
| 両基板でそろえると、GPIO定義、起動処理、CANの共有定義を共通のコードにできる | 方針 | [Srcの構成](https://github.com/wasa-birdman-43rd/Src#readme) |

## 影響

| 反映先 | 変える内容 | 状態 |
| --- | --- | --- |
| Src | 両基板のプロジェクトをESP-IDF v5.5.3で作る | 反映済み |
| Cockpit仕様 §12.1、§12.6、§17 | 開発環境を確定に変え、未決定事項から外す | 反映済み |
| Tail仕様 §12 | 開発環境にESP-IDF v5.5.3を加える | 反映済み |

## 未決定のこと

Cockpit仕様 §17のOPEN-22「ADCのSPIの実装」。Arduinoの`transfer32`を使う(c)は選べなくなったが、(a)と(b)の扱いは決めていない。

実機での動作は未確認（2026-12-23時点で確認したのは、両基板のビルドだけ）。

## 見直す条件

必要なドライバがESP-IDF v5.5.3で動かないと分かったとき。
