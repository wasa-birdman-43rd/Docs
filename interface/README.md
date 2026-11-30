# 通信・信号インターフェース

ノード間通信、コネクタ、信号仕様を管理します。

## CAN

- 通信速度: 500 kbps
- 主な接続範囲: コックピット–テール
- 物理層・機能条件・通信仕様の決定状況は [操舵CAN共通仕様](../specifications/steering_can_interface.md) を参照
- 正式なID割当は [CAN ID台帳](can_id_list.md) に記録する。暫定の具体値は [コックピットのメッセージ案](../specifications/cockpit_control_board_spec.md#9-canメッセージ初版未凍結) を参照

CAN ID、データ長、周期、送信元、受信先、フェイルセーフ動作は、実装前にこのディレクトリで仕様化します。
