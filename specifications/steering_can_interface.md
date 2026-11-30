# Steering CAN Interface — Shared Status

更新日: 2026-11-29  
文書状態: **Draft / 未凍結**  
対象: Cockpit Steering Board / Tail Steering Board / Measurement Board

---

## 1. この文書の役割

本書は、3基板で共通に扱う操舵CANの「確定済み範囲」と「未決定範囲」を一か所にまとめる。個別基板仕様と記述が衝突した場合、本書の状態表示を優先する。

## 2. 確定済みの物理層

- CAN 2.0、500 kbps
- Cockpit、Tail、Measurementの3ノードを同一バスへ接続
- CockpitとTailを物理端とし、各120 Ω終端
- MeasurementはCockpit付近から目標0.3 m以下の短いスタブ、終端なし
- CANH / CANLはAWG24ツイストペア、GNDを併走
- コネクタはJST XA 4極。3極コネクタとの誤挿入防止はハウジングの極数差による
  - Pin 1: CANH
  - Pin 2: CANL
  - Pin 3: CAN_GND
  - Pin 4: NC
- 2026-11-30の採用方針：Cockpit・Tailは **TCAN3413DR**（SOIC-8）に統一。Measurementも同品を標準候補とする。SN65HVD230は旧作業図の部品として扱う。[回路図照合](schematic_review.md) を参照。
- TVSは **ESD2CANFD24DBZRQ1** に統一。旧PESD2CANFD24V-TはDigiKeyでの調達難により変更。
- CMCは初期実装なし。必要ならフットプリントを用意して0 Ωバイパス。
- CockpitとTailはGPIO4=TX、GPIO5=RX、GPIO40=STB。
- TXD・STBは各10 kΩで3.3 Vへpull-up。起動時Standby、TWAI初期化後にSTBをLowにしてNormalへ移行。

### 共通周辺回路

| 部品・端子 | 接続・定数 |
| --- | --- |
| TCAN3413DR pin 1 TXD / pin 4 RXD | GPIO4 / GPIO5 |
| pin 2 GND | GND |
| pin 3 VCC / pin 5 VIO | 3.3 V、各100 nF＋共通10 µF |
| pin 6 CANL / pin 7 CANH | CANL / CANH |
| pin 8 STB | GPIO40、10 kΩ pull-up |
| TVS ESD2CANFD24DBZRQ1 | SOT-23（DBZ）、pin 1=CANH、pin 2=CANL、pin 3=GND |
| 終端 | Cockpit・Tail各120 Ω ±1%、Measurementなし |

TVSは双方向2ch、VRWM=24 V、容量typ. 2.5 pF、AEC-Q101。コネクタ直近に配置し、GNDへの経路を短くする。TCAN3413のバス端子耐圧±58 Vとの組合せは、実際の過渡電流・配線寄生・最大クランプ条件を含めて検証する。旧部品との差し替え時はシンボルとパッド番号を確認する。

参考：[TCAN3413](https://www.ti.com/product/TCAN3413) ／ [ESD2CANFD24-Q1](https://www.ti.com/product/ESD2CANFD24-Q1) ／ [TVSデータシート（HTML）](https://www.ti.com/document-viewer/ESD2CANFD24-Q1/datasheet)。

## 3. 確定済みの機能条件

- Measurementが未接続、電源OFF、再起動中でもCockpit–Tail操舵が成立する
- Measurementの応答や時刻同期完了を操舵成立条件にしない
- CockpitからTailへの操舵指令は約50 Hz
- 正規化操舵値はint16_t、-10000〜+10000を-100〜+100 %として扱う
- sequenceはuint16_tを基本とする
- Cockpitからの時刻同期は約10 Hz
- CAN timeout初期値は300 ms
- timeout後はTailが最後の有効trim位置へ約0.7 sでsmooth return
- 通信復帰時はrate-limited recovery
- USB給電でCockpitが起動した場合も有効指令を送信し、サーボが動く可能性を許容する

## 4. 現在の候補（未凍結）

- 11-bit standard ID
- Node ID: Reserved=0、Cockpit=1、Tail=2、Measurement=3
- ID構成: Priority 2 bit / Node ID 4 bit / Message Type 5 bit
- Cockpit仕様書に記載された0x020〜0x223のID案
- Steering Stick Command、Trim Command、Power Status、Time Syncの各payload案

これらは回路図作成を妨げない範囲の作業案であり、ファームウェア共通ヘッダ作成時に確定する。

## 5. 未決定事項

- 全CAN IDと優先順位
- byte order
- signed値、単位、固定小数点スケール
- validity / armed / fault flagのビット割当
- sequence wrapと片側再起動時の扱い
- boot_id / session_idの要否
- trim状態の正本と再同期手順
- Rudder / Elevatorの正方向
- Tail status、実舵角、電流、faultのpayload
- Measurementノードの送信周期・帯域上限
- protocol versionと設定version / CRC
- bus-off復帰方針とerror counterの診断送信

## 6. 結合試験で確認する故障

- Measurement未接続
- Measurement電源OFF
- Measurementの連続再起動
- Measurement送信過多
- Measurement枝のCANHまたはCANL断線
- Measurement枝のCANH–CANL短絡
- Measurement枝のCAN線–GND短絡
- Cockpit USB接続中のTail起動・停止
- 全ノード接続時のCANH–CANL約60 Ω
- 最大ハーネス長・実配置での波形、error counter、bus-off発生有無


## 7. BBM検証

操舵BBM基板は2026-11-29に発注しない方針を決定。SSCI-110044 TCAN3413モジュール3枚は購入済みで、配線・終端・従来の段階試験は [BBM試験計画（履歴）](../tests/steering_bbm_test_plan.md) に残す。

今後の試験ではTCAN3413統一バス、長配線、電源断、TXD LOW固着、起動時Standby、サーボ負荷時を対象とする。代替の治具と手順は未確定。ESP32-S3内蔵TWAIではClassic CANフレームを使用する。全体の参照先は [試験資料の目次](../tests/README.md) を参照。
