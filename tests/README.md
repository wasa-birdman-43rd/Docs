# 操舵・計測の試験資料

2026-11-29の判断で**操舵BBM基板は発注しない**。購入済みのTCAN3413モジュール（SSCI-110044 ×3）と既存の試験項目は参照できる。代替の治具・配線と試験日程は未決定。下表は試験の参照先を示す。

| 確認すること | 参照先 |
| --- | --- |
| **操舵のファームウェアを、実機で初めて動かすときの順番** | [実機で初めて動かす手順](steering_first_run.md) |
| 設計と回路図の照合、試験前に解消する差分 | [回路図照合](../specifications/schematic_review.md) |
| コックピットの電源、USB、ADC、CAN、トリム | [コックピットの初回試作検証](../specifications/cockpit_control_board_spec.md#16-検証項目) |
| テールの電源、ICS、電流監視、2サーボ負荷 | [テールの検証チェックリスト](../specifications/tail_control_board_spec.md#16-検証項目) |
| CAN長配線、計測基板断・短絡、タイムアウト | [操舵CANの結合試験項目](../specifications/steering_can_interface.md#6-結合試験で確認する故障) |
| 購入済みモジュールの配線・終端、従来の段階試験 | [操舵BBM試験計画（履歴）](steering_bbm_test_plan.md) |

## 試験記録

試験記録は [テンプレート](../templates/test-record.md) から作り、`tests/records/` に置く。合否基準は試験の前に書く。期待と違う動作は `defects/` に [不具合記録](../templates/defect.md) を作る。書き方は [文書テンプレート](../templates/README.md) を参照。
