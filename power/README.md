# Power

電源系統、配電、保護、電圧・電流要件を管理します。

## 現在の基本方針

- コックピット系統とテール系統は基本的に別電源系統とする
- 操舵系統の生存を最優先する
- サーボなど大電流負荷による電圧降下・ノイズが制御系へ与える影響を考慮する

## 各基板の電源資料

- [Cockpitの主電源案](../specifications/cockpit_control_board_spec.md#5-主電源)
- [Tailの主電源と制御用分岐](../specifications/tail_control_board_spec.md#5-main-power)
- [作業中の電源回路と設計案の照合](../specifications/schematic_review.md)

## 共通して確認する項目

- バッテリー構成
- DC/DC構成
- ヒューズ・保護素子
- 電源監視
- GND / CAN GND の接続方針
- コネクタと配線サイズ
