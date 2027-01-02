# WASA 43代 鳥人間電装 設計資料

操舵・計測の構成、設計方針、判断理由、試験計画を管理します。

## 目次

| 知りたいこと | 資料 |
| --- | --- |
| 操舵・計測の役割、電源系統 | [システム全体構成](architecture/README.md) ／ [電源・配電](power/README.md) |
| コックピットのジョイスティック、トリム、電源、CAN | [コックピット操舵基板の設計仕様](specifications/cockpit_control_board_spec.md) |
| テールのサーボ、ICS、電源、電流計測 | [テール操舵基板の設計仕様](specifications/tail_control_board_spec.md) |
| センサー、記録、スマホとLoRaへの送信（草案） | [計測基板の設計仕様](specifications/measurement_board_spec.md) |
| パイロットのスマホに出す画面の5案、追走用のアプリ、地図と軌跡、傾き、風、禁止区域の警告（草案） | [パイロット用のスマホ表示アプリ](specifications/pilot_display.md) |
| GNDの電位差、温度、信号の波形などの計算結果 | [操舵基板の解析](specifications/steering_board_analysis.md) |
| どこまで回路図に反映済みか | [コックピット・テールの回路図照合](specifications/schematic_review.md) |
| CANの配線、通信仕様、未決定のID | [操舵CAN共通仕様](specifications/steering_can_interface.md) ／ [CAN ID台帳](interface/can_id_list.md) |
| 飛行記録で何を残すか、3台の分担 | [loggerの要件](specifications/logger_requirements.md) |
| 書込み、舵の中立の設定、点検、診断をPCで行うソフト（草案） | [操舵基板の整備ソフト](specifications/maintenance_tool.md) |
| ファームウェアのタスク、状態、再起動の後の動き、進める順（草案） | [操舵基板のファームウェア設計](specifications/firmware_design.md) |
| 実際の航空機の操縦系から取り入れること、まねしないこと（調査と提案） | [実機から参考にすること](specifications/aircraft_reference.md) |
| コードの書き方の決まりと、その理由 | [コーディング規則の決定](decisions/records/2027-01-01_coding-rules.md) |
| 飛行中にテールが再起動したときの危険の比較（計算） | [Tailの飛行中の再起動の計算](specifications/tail_restart_analysis.md) |
| 標準使用部品・型番・LCSC品番・調達先 | [43代鳥人間 電装標準使用部品表](https://docs.google.com/spreadsheets/d/1PDnIVh5GBuDvMYLkREUNBIih_oc7Fb2CPZKs0JUhPpE/edit)（Googleスプレッドシート） |
| 予算案の作成、購入前の残額確認、立替精算 | [電装班の予算の立て方・使い方](budget/README.md) |
| 回路図と基板の描き方、配線の幅、ビア、KiCadの設定（一旦確定） | [回路図と基板の設計ルール](specifications/board_design_rules.md) |
| なぜその構成を選んだか | [設計判断の記録](decisions/electrical_design_decisions.md)（一覧） |
| 試験項目・過去のBBM計画 | [試験資料の目次](tests/README.md) |
| 試験記録、不具合、設計判断、基板仕様の書き方 | [文書テンプレート](templates/README.md) |
| KiCadプロジェクトを開きたい | [Hardの基板一覧](https://github.com/wasa-birdman-43rd/Hard#readme) |
| ファームウェアのコード、ビルド方法 | [Src](https://github.com/wasa-birdman-43rd/Src#readme) |

## 現在の設計状況

- **テール** は、仕様書v1.4を実回路（Hard `feature/Tail` `5c918a6`）に合わせました（2026-12-28）。発注はこれからです。飛行までに対処を決める点を [仕様書の§1.2](specifications/tail_control_board_spec.md#12-実回路で見つかった注意点) にまとめています。
- **コックピット** は設計仕様v1.1を確定しました（2026-12-18。現在はv1.6）。Tailの実回路を流用し、変更点だけを定義しています。ジョイスティックは外付けADC（ADS7038）で読み、操舵系の診断記録用にmicroSDを載せます。KiCad回路図・PCBはTail `db9ee20` から複製して作成します（Hardの既存の作業シートは使いません）。
- **共通CAN** は配線と機能条件を定義済みです。トリムの再同期の方法は決めました（[2026-12-28](decisions/records/2026-12-28_trim-resync.md)）。正方向と、トリムを割合で送ることも決めました（[正方向](decisions/records/2026-12-30_steering-direction.md)、[トリム](decisions/records/2026-12-30_trim-ratio.md)）。IDとペイロードは、操舵の3本（[2027-01-01](decisions/records/2027-01-01_can-steering-frames.md)）、電圧と電流の8本（[2027-01-02](decisions/records/2027-01-02_power-over-can.md)）、状態と時刻の6本（[2027-01-02](decisions/records/2027-01-02_status-can.md)）、Cockpitの状態と診断（[2027-01-02](decisions/records/2027-01-02_cockpit-status-can.md)）を決めました。ほかは未凍結です。
- **試験** は操舵BBM基板を発注しない方針です。代替手順は未確定で、既存の試験項目と購入済みモジュールは引き続き参照できます。

## 標準使用部品表

[43代鳥人間 電装標準使用部品表](https://docs.google.com/spreadsheets/d/1PDnIVh5GBuDvMYLkREUNBIih_oc7Fb2CPZKs0JUhPpE/edit) は、各基板で共通使用する部品の選定・調達に用いる。初版は [Tail回路図 d1cd531](https://github.com/wasa-birdman-43rd/Hard/commit/d1cd531a65ed29c2f43fb5392a2d8a87b8dd4bbf) に基づく51種類（2026-12-15）。2026-12-16にTail制御電源のFB501評価用として高電流0 Ωとフェライトビーズ3候補を追加（計55種類）。FB501は回路図未反映の追加案で、4候補は同一位置の択一実装。初期実装案の0 Ωのみ数量1、交換候補は数量0とする。標準候補と用途依存部品を区別し、採用前に定格・ランド・在庫・PCBA料金区分を確認する。部品表の登録は設計凍結や実機検証の完了を意味しない。

## 資料を更新するとき

試験記録、不具合、設計判断、新しい基板の仕様は、[文書テンプレート](templates/README.md) から作ります。資料全体の決まりは [AGENTS.md](AGENTS.md) にあります。

採用方針や作業案は各基板の仕様書、判断理由は設計判断の記録、実際に描かれた回路はHardのKiCadデータで確認します。回路図との照合を更新するときは、[回路図照合](specifications/schematic_review.md) に対象コミットと確認範囲を記録します。実測結果を記録するときは、基板版・ファームウェア版・試験条件も残します。
