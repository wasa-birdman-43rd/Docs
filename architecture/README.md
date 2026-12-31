# システム全体構成

電装システム全体の構成と、各ノードの責務を管理します。

## 現在の基本方針

- コックピットとテール間の通信は CAN を使用する
- CAN 通信速度は 500 kbps
- CAN はコックピット–テール間を主対象とし、翼端までは配線しない
- コックピット系統とテール系統の電源は基本的に分離する
- 故障時でも操舵系統を可能な限り生存させることを優先する

## ノード別の資料

| ノード | 主な役割 | 参照先 |
| --- | --- | --- |
| コックピット | ジョイスティック・トリム入力、操舵指令の送信 | [コックピット仕様](../specifications/cockpit_control_board_spec.md) |
| テール | 指令の受信、ICSによるサーボ駆動、フェイルセーフ | [テール仕様](../specifications/tail_control_board_spec.md) |
| 計測基板 | 操舵CAN上の情報を含む計測・記録 | [計測基板仕様（草案）](../specifications/measurement_board_spec.md) ／ [共通CAN仕様と故障時の確認項目](../specifications/steering_can_interface.md) ／ [loggerの要件](../specifications/logger_requirements.md) |
