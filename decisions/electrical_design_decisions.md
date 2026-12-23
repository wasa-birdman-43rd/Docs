# 設計判断の記録

[設計資料の目次に戻る](../README.md#目次)

「なぜそう決めたか」は、[records/](records/) に1件1ファイルで残します。書き方は [文書テンプレート](../templates/README.md) を参照してください。

決めた人は `decided_by`、今も有効かどうかは `status` で、どちらも各記録の先頭にあります。「採用」が有効な決定、「置換済み」は後の決定に置き換わったものです。

```sh
python3 .github/scripts/check_records.py --list          # 全文書の状態と要約
git grep -l '^status: 採用' -- decisions/records         # 今も有効な決定
```

## 旧判断ログとの対応

2026-12-23より前の決定は、このファイルに日付順の節として書かれていました。2026-12-23に、内容を変えずに1件ずつの記録へ分けました。古い文書やコミットが指す節は、次の表で探せます。

- 移す前の全文は [`fc9e2b9` の判断ログ](https://github.com/wasa-birdman-43rd/Docs/blob/fc9e2b910f71e04b608ccd17df981d0be174b8b5/decisions/electrical_design_decisions.md) にあります。
- 決めた人は、各記録の先頭の `decided_by` にあります。ログに書かれていなかった37件は、2026-12-23に本人に確認して `masakinumata` としました。
- 選択肢の利点と欠点など、当時の記録に無い項目は「未確認」にしています。

| 旧判断ログの節 | 記録 |
| --- | --- |
| 2026-09-30 — テール操舵基板を4層基板とする、銅厚を1 ozとする、取付穴を四隅4か所とする | [Tailを4層・銅厚1 ozとし取付穴を四隅に設ける](records/2026-09-30_tail-pcb-stackup.md) |
| 2026-09-30 — 基板厚を1.2 mmとする | [Tailの基板厚を1.2 mmとする](records/2026-09-30_tail-board-thickness.md) |
| 2026-10-01〜2026-10-02 — MCUとファームウェア | [TailのMCUとタスクの優先順位](records/2026-10-02_tail-mcu-firmware.md) |
| 同 — サーボとICS | [Tailのサーボ、給電、ハーネスの構成](records/2026-10-02_tail-servo-and-harness.md) ／ [ICSの電圧変換にSN74LV1T125系を使う](records/2026-10-02_tail-ics-lv1t125.md) |
| 同 — CAN | [TailのCANの速度、終端、CMC](records/2026-10-02_tail-can.md) ／ [TailのCANコネクタをXA 3極、TVSをPESD2CANFD24V-Tとする](records/2026-10-02_tail-can-connector-tvs.md) |
| 同 — 主電源の配電 | [Tailの主電源をスター配線とし大電流経路に直列素子を入れない](records/2026-10-02_tail-main-power-star.md) |
| 同 — 制御系統の保護、ロジック用3.3 V電源、ICS用5 V電源、INA226による電流監視 | [Tailの制御電源、USB、電流監視の初期構成](records/2026-10-02_tail-control-power.md) |
| 同 — USBと電源切替 | [TailのUSBの使い方と電源切替の優先順位](records/2026-10-02_tail-usb-and-power-mux.md) ／ [Tailの制御電源、USB、電流監視の初期構成](records/2026-10-02_tail-control-power.md) |
| 同 — リセットとウォッチドッグ | [Tailの外部ウォッチドッグとWDIの扱い](records/2026-10-02_tail-watchdog.md) |
| 同 — LED | [TailのLEDを緑と赤だけにする](records/2026-10-02_tail-led.md) |
| 同 — 専用テストポイント | [Tailの専用テストポイントを4点に絞る](records/2026-10-02_tail-test-points.md) |
| 2026-10-03 — 整合性確認・追加決定、現時点の未決定事項 | [Tailの電源コネクタをJST VH、外形の目標を60 × 60 mmとする](records/2026-10-03_tail-connector-and-outline.md) |
| 2026-10-05〜2026-10-12 — コックピット設計・整合性レビュー・BBM | [Cockpitを操舵専用の基板とし計測基板と分ける](records/2026-10-12_cockpit-dedicated-board.md) ／ [操舵と計測を同じCANにつなぎコネクタをXA 4極とする](records/2026-10-12_shared-can-bus.md) ／ [CANコネクタの1番をCANH、2番をCANLとする](records/2026-10-12_can-pinout-canh-first.md) ／ [Cockpitの初期案（電源、電流監視、GPIO）](records/2026-10-12_cockpit-draft-power-gpio.md) ／ [回路図を確定する前に操舵系のBBM試験を行う](records/2026-10-12_bbm-before-schematic.md) |
| 2026-11-27 — サーボ電源の3S LiPo直結を維持 | [サーボ電源の3S LiPo直結を続ける](records/2026-11-27_tail-servo-3s-direct.md) |
| 2026-11-29 — ICS変換回路とサーボインターフェース回路図の作業進捗 | [Tailの各サーボ枝に10 mΩのシャントを入れて電流を測る](records/2026-11-29_tail-servo-current-sense.md) ／ [ICSの送信側をTXU0101DBVRにする](records/2026-11-29_tail-ics-tx-txu0101.md) |
| 2026-11-29 — テール電源シート更新・部品調達性・CAN変更 | [Tailの電源をLMR51420、TPS7B6950、AMS1117で組み直す](records/2026-11-29_tail-power-sheet.md) ／ [TailのCANトランシーバをSN65HVD230へ変える](records/2026-11-29_tail-can-sn65hvd230.md) |
| 2026-11-29 — テールサーボの基板側XA 3極と3S直結を確定 | [Tailのサーボ用コネクタXA 3極と3S直結を確定条件とする](records/2026-11-29_tail-servo-connector-fixed.md) |
| 2026-11-29 — ICS変換のHi-Z定格・部分電源遮断再レビュー | [ICSの送信側をTXU0101DBVRにする](records/2026-11-29_tail-ics-tx-txu0101.md) ／ [ICSの受信側をSN74LVC1G125DBVRにする](records/2026-11-29_tail-ics-rx-lvc1g125.md) |
| 2026-11-29 — BBM基板の発注方針変更 | [操舵系のBBM基板を発注しない](records/2026-11-29_bbm-not-ordered.md) |
| 2026-11-30 — テールのICS受信側にシュミット入力を採用 | [ICSの受信側をシュミット入力のSN74LVC1G97DBVRにする](records/2026-11-30_tail-ics-rx-lvc1g97.md) |
| 2026-11-30 — CANトランシーバとTVSの統一 | [CANトランシーバをTCAN3413DRに統一する](records/2026-11-30_can-transceiver-tcan3413.md) ／ [CAN用TVSをESD2CANFD24DBZRQ1にする](records/2026-11-30_can-tvs-esd2canfd24.md) |
| 2026-12-12 — LED表示色と診断方針の変更 | [LEDの色の意味を統一し青色LEDを使う](records/2026-12-12_led-colors.md) |
| 2026-12-12 — LEDの昼夜視認性・バッファ・CAN TVSの更新 | [LEDを昼間にも見える明るさにし状態監視をバッファで分ける](records/2026-12-12_led-visibility-and-buffers.md) ／ [CAN用TVSの基準品をESD2CAN24DBZRQ1にする](records/2026-12-12_can-tvs-esd2can24.md) |
| 2026-12-16 — Tail制御電源のフェライトビーズ評価案 | [Tailの制御電源にFB501の位置を設け初期は0 Ωを実装する](records/2026-12-16_tail-fb501-zero-ohm.md) |
| 2026-12-17 — 操舵CANコネクタの1番と2番を入れ替え | [CANコネクタの1番をCANL、2番をCANHとする](records/2026-12-17_can-pinout-canl-first.md) |
| 2026-12-18 — 基板厚・CANコネクタ形状・Cockpit構成の決定 | [CockpitとTailの基板厚を1.6 mmとする](records/2026-12-18_board-thickness.md) ／ [CANコネクタを横型のS04B-XASK-1とする](records/2026-12-18_can-connector-side-entry.md) ／ [Cockpitの電流監視、CANコネクタ、表示、外形を決める](records/2026-12-18_cockpit-board-composition.md) |
| 2026-12-18 — Cockpit設計仕様v1.1の確定 | [CockpitをTailの実回路から作る設計仕様v1.1を確定する](records/2026-12-18_cockpit-spec-v1-1.md) ／ [Cockpitの逆接保護をPMOSとSMBJ14Aにする](records/2026-12-18_cockpit-reverse-protection.md) ／ [USB接続中の電池抜去でESP32がリセットされ得ることを許容する](records/2026-12-18_usb-battery-removal-reset.md) ／ [FB501に初回発注からフェライトビーズを実装する](records/2026-12-18_fb501-bead.md) ／ [ジョイスティックを外付けADCのADS7038で読む](records/2026-12-18_cockpit-external-adc.md) ／ [ジョイスティックの入力回路と差し違え対策を決める](records/2026-12-18_cockpit-joystick-circuit.md) ／ [入力異常の候補中に指令を保持する方法を決める](records/2026-12-18_cockpit-input-hold-logic.md) ／ [診断記録用のmicroSDを操舵から切り離して載せる](records/2026-12-18_cockpit-microsd.md) ／ [CockpitのGPIOをTailとそろえて割り当てる](records/2026-12-18_cockpit-gpio.md) |
| 2026-12-18 — JLC在庫による共通部品の差し替え（Tail・Cockpit） | [JLCの在庫に合わせて共通部品6品目を差し替える](records/2026-12-18_jlc-common-parts.md) |
