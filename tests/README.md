# 操舵・計測の試験資料

2026-11-29の判断で**操舵BBM基板は発注しない**。購入済みのTCAN3413モジュール（SSCI-110044 ×3）と既存の試験項目は参照できる。代替の治具・配線と試験日程は未決定。下表は試験の参照先を示す。

| 確認すること | 参照先 |
| --- | --- |
| 設計と回路図の照合、試験前に解消する差分 | [回路図照合](../specifications/schematic_review.md) |
| Cockpitの電源、USB、ADC、CAN、トリム | [Cockpitの初回試作検証](../specifications/cockpit_control_board_spec.md#19-初回試作の通電検証順序) |
| Tailの電源、ICS、電流監視、2サーボ負荷 | [Tailの検証チェックリスト](../specifications/tail_control_board_spec.md#19-verification-checklist) |
| CAN長配線、Measurement断・短絡、タイムアウト | [操舵CANの結合試験項目](../specifications/steering_can_interface.md#6-結合試験で確認する故障) |
| 購入済みモジュールの配線・終端、従来の段階試験 | [操舵BBM試験計画（履歴）](steering_bbm_test_plan.md) |

## 試験記録に残す項目

- 目的と合否基準
- 使用機材、配線、基板の版・回路図コミット、ファームウェアの版
- 試験条件と手順
- 結果、波形・ログの保存先、合否
- 不具合、再現条件、未試験の範囲
