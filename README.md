# WASA 43代 鳥人間電装 設計資料

操舵・計測の構成、設計方針、判断理由、試験計画を管理します。

## 目次

| 知りたいこと | 資料 |
| --- | --- |
| 操舵・計測の役割、電源系統 | [システム全体構成](architecture/README.md) ／ [電源・配電](power/README.md) |
| Cockpitのジョイスティック、トリム、電源、CAN | [Cockpit操舵基板の設計案](specifications/cockpit_control_board_spec.md) |
| Tailのサーボ、ICS、電源、電流計測 | [Tail操舵基板の設計仕様](specifications/tail_control_board_spec.md) |
| どこまで回路図に反映済みか | [Cockpit・Tailの回路図照合](specifications/schematic_review.md) |
| CANの配線、通信仕様、未決定のID | [操舵CAN共通仕様](specifications/steering_can_interface.md) ／ [CAN ID台帳](interface/can_id_list.md) |
| なぜその構成を選んだか | [設計判断ログ](decisions/electrical_design_decisions.md) |
| 試験項目・過去のBBM計画 | [試験資料の目次](tests/README.md) |
| KiCadプロジェクトを開きたい | [Hardの基板一覧](https://github.com/wasa-birdman-43rd/Hard#readme) |

## 現在の設計状況

- **Tail** は回路図を作業中。ICS受信IC U4の変更方針とGitHubの回路図に差があります。
- **Cockpit** は設計案と、電源・ESP32コアの作業シートがあります。親回路図への階層接続はこれからです。
- **共通CAN** は配線と機能条件を定義済みです。ID・payload・トリム再同期は未凍結です。
- **試験** は操舵BBM基板を発注しない方針です。代替手順は未確定で、既存の試験項目と購入済みモジュールは引き続き参照できます。

## 資料を更新するとき

採用方針や作業案は各基板の仕様書、判断理由は設計判断ログ、実際に描かれた回路はHardのKiCadデータで確認します。回路図との照合を更新するときは、[回路図照合](specifications/schematic_review.md) に対象コミットと確認範囲を記録します。実測結果を記録するときは、基板版・ファームウェア版・試験条件も残します。
