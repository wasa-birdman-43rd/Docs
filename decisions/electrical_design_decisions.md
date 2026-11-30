# Electrical Design Decisions

電装設計で「なぜそう決めたか」を残すための設計判断ログです。

各節は当時の記録です。現在の設計方針は [基板・CANの仕様](../README.md#目次)、KiCadへの反映は [回路図照合](../specifications/schematic_review.md) を参照してください。

## 主な判断へのリンク

- [CANトランシーバ・TVSの統一（2026-11-30）](#2026-11-30--canトランシーバとtvsの統一)

- [Tailの積層と基板厚（2026-09-30）](#2026-09-30--テール操舵基板を4層基板とする)
- [Cockpit設計・共通CAN・当初のBBM計画（2026-10-05〜12）](#2026-10-052026-10-12--cockpit設計整合性レビューbbm)
- [Tailの電源・CAN部品の変更（2026-11-29）](#2026-11-29--tail電源シート更新部品調達性can変更)
- [サーボのXA 3極・3S直結（2026-11-29）](#2026-11-29--tailサーボの基板側xa-3極と3s直結を確定)
- [BBM基板の発注方針（2026-11-29）](#2026-11-29--bbm基板の発注方針変更)
- [ICS受信側のシュミット入力採用（2026-11-30）](#2026-11-30--tailのics受信側にシュミット入力を採用)

---

## 2026-09-30 — テール操舵基板を4層基板とする

### Decision

テール操舵基板は4層基板で設計する。

基本スタックアップ:

- L1: 部品・信号
- L2: 全面 GND
- L3: 電源 + 低速信号
- L4: 信号・電源

### Reason

GNDプレーンを確保し、CAN・MCU・電源・サーボ系が同居する基板でリターンパスとノイズ耐性を確保しやすくするため。

---

## 2026-09-30 — 銅厚を1 ozとする

### Decision

テール操舵基板の銅厚は 1 oz とする。

### Reason

2 oz は基板コスト増が大きいため採用しない。サーボ電源の BAT+ / GND は、1 ozでも十分な配線幅・ポリゴン面積を確保し、電圧降下と発熱を抑える。

---

## 2026-09-30 — 基板厚を1.2 mmとする

### Decision

テール操舵基板の基板厚は 1.2 mm とする。

---

## 2026-09-30 — 取付穴を四隅4か所とする

### Decision

テール操舵基板は四隅に M3 用 NPTH 取付穴を4つ設ける。取付穴はGNDへ接続しない。

---

# 2026-10-01〜2026-10-02 — テール操舵基板 詳細設計

## MCU / Firmware

### Decision

- MCU: ESP32-S3-WROOM-1-N16R8
- 開発環境: PlatformIO
- FreeRTOSタスクを CAN RX / Steering + ICS / CAN TX に分離する
- 優先度は CAN RX > Steering + ICS > CAN TX を基本とする

### Reason

操舵通信とサーボ処理を計測処理から分離し、操舵を最優先で生存させるため。

---

## Servo / ICS

### Decision

- Rudder / Elevator とも KRS-5034HV
- 2台を同一ICS SIOバスへ接続し、サーボIDで区別する
- 実位置をICSから取得する
- サーボ電源は3S LiPoを直接使用する
- サーボ側はKRS純正コネクタ、基板側は JST XA 3pin
- 基板から2サーボへスター配線する
- サーボハーネスは VCC / GND / SIO の3本すべて **AWG20** で統一する
- Rudder / Elevator各枝に個別ヒューズは搭載しない
- ICS 3.3V/5V変換は近藤科学の3.3V対応回路を基本とし、SN74LV1T125系を使用する
- ICS_SIGは5Vへ2.2 kΩでプルアップする

### Reason

既存KRS資産との互換性と、実績のあるICS回路を優先する。独自簡略回路による5V信号のESP32への流入を避ける。

---

## CAN

### Decision

- Cockpit ↔ Tail は CAN 500 kbps
- Tailは物理終端ノードとし、120 Ω終端を常時実装する
- 当時のTail側CANコネクタは JST XA 3pin（CANH / CANL / GND）。2026-10-05の追補でXA 4pinへ変更済み。
- CANH/CANLはAWG24ツイストペアを基本とする
- CAN TVSは **Nexperia PESD2CANFD24V-T** を使用する
- CAN CMCはフットプリントのみ用意し、初期実装はDNI、0 Ω×2でバイパスする

### Reason

500 kbpsで必要十分な帯域を確保しつつ、終端条件を固定して現場での設定ミスを減らす。CMCはEMI改善余地を残しつつ、初版で不要な直列故障点を増やさない。

---

## Main power distribution

### Decision

3S LiPo入力点から Rudder / Elevator / Control branch へスター分配する。

主電源スイッチは基板上に直列配置せず、3S LiPo〜基板間のハーネス側に置く。

サーボ大電流経路には制御枝用の逆接MOSFETやTVSを直列に入れない。

### Reason

操舵2系統共通の半導体故障点を増やさないため。主電源スイッチもハーネス側に置き、基板の大電流経路を単純化する。

---

## Control branch protection

### Decision

制御枝は以下の順を基本とする。

```text
3S LiPo
  -> 1812L110/33MR PTC
  -> TSM2309CX RFG P-channel MOSFET reverse-polarity protection
  -> CONTROL_BAT
       -> SMAJ15A TVS to GND
       -> AP63200 -> 3.3V_MAIN
       -> AP7387-50SA-7 -> 5V_ICS
```

- PTC: Littelfuse 1812L110/33MR
- Reverse-polarity PMOS: TSM2309CX RFG
- PMOS gate pull-down: 10 kΩ
- PMOS gate-source clamp: 15 V Zener（BZT52C15系、Cathode=Source / Anode=Gate）
- Control-bus TVS: SMAJ15A, unidirectional
- Control input bulk: 220 µF / 25 V + local ceramics

### Reason

PTCをTVSより上流に置き、TVS短絡故障時に制御枝だけを切り離せるようにする。PMOSは制御枝だけへ入れ、操舵2軸の共通故障点にしない。

---

## 3.3V logic supply

### Decision

- Buck: AP63200WU-7
- Vout: 3.3 V
- Switching frequency: 500 kHz
- Inductor: **TDK SPM6530T-6R8M**（6.8 µH, shielded, 4 A級, DCR約53 mΩ）
- FB: 196 kΩ / 62 kΩ, 1%
- Cff: 100 pF
- Cbst: 100 nF
- IC local Cin: 10 µF ceramic + 0.1 µF
- Cout: 22 µF ×2 ceramic
- ENは基本的に自動起動とする

---

## ICS 5V supply

### Decision

TPS7A2450から高耐圧LDOへ変更し、Diodes Incorporated AP7387-50SA-7 を採用する。

- Output: 5.0 V
- Input voltage class: 60 V
- Output current class: 150 mA
- Package: SOT-23
- Cin: 1 µF ceramic
- Cout: 10 µF ceramic, X5R/X7R
- Source: CONTROL_BAT

### Reason

TPS7A2450の入力耐圧ではTVSクランプとのマージンが小さい。高耐圧LDOへ変更して、3Sの過渡保護設計を単純化する。

---

## USB / Power MUX

### Decision

- USB Type-C: HRO TYPE-C-31-M-12
- USB 2.0 Device only
- CC1 / CC2: 各5.1 kΩ to GND
- USB ESD: USBLC6-2SC6
- D+ / D-: 各22 Ω series
- USB給電はロジックのみ。サーボへは供給しない
- USB 5V -> AP7361C-33E-13 -> 3.3V_USB
- Main: AP63200 -> 3.3V_MAIN
- TPS2116で 3.3V_MAIN を優先、3.3V_USB をバックアップ
- MUX出力を 3.3V_LOGIC とする
- USB Type-C shell / shieldは **330 Ω ∥ 0.1 µF** でPCB GNDへ接続する

---

## INA226 current monitoring

### Decision

INA226を3個搭載し、Rudder / Elevator / 3.3V Logicを個別に計測する。

| Measurement | I2C address | Shunt |
|---|---:|---:|
| Rudder | 0x40 | 10 mΩ |
| Elevator | 0x41 | 10 mΩ |
| 3.3V Logic | 0x44 | 50 mΩ |

- INA226 ×3、I2C address、配置方針、Shunt値は確定
- Shunt抵抗の具体MPNは設計上固定しない。必要な抵抗値・定格・精度・サイズを満たすものを実装時に選定する
- Logic shuntはTPS2116の後段、3.3V_LOGIC負荷の手前に配置する
- INA226 supply: 3.3V_LOGIC
- I2C pull-up: SDA/SCL各4.7 kΩ to 3.3V_LOGIC
- ALERTは初版では使用しない
- シャントセンスはKelvin配線とする

### Reason

既存のINA226資産を再利用し、Rudder / Elevator / Logicの電流を時系列で記録できるようにする。Shunt値は 10 mΩ / 10 mΩ / 50 mΩ とする。

---

## Reset / Watchdog

### Decision

- 外付けWDT: **TPS3820-33DBVR**
- WDI: ESP32-S3 GPIO15（WOBCハードウェアを踏襲）
- WDI-GND 1 kΩはフットプリントのみ用意し、初期実装はDNP
- 起動中はWDIをHigh-Zとし、アプリケーション初期化後にGPIO出力化してWDT監視を開始する

### Reason

WDIを常時1 kΩでGNDへ落とすと、初回書込みやブートローダ動作中にもWDT制約が掛かり、書込み・起動を妨げる可能性があるため。起動後の実行中ハングを主な監視対象とする。

WDIをどのタスク健全性条件でkickするかはファームウェア設計で確定する。

---

## LED

### Decision

- PWR: Green, GPIOなし、3.3V_LOGIC表示
- STAT: Green, GPIO42
- ERROR: Red, GPIO41
- Blue LEDは使用しない
- STATはheartbeat / CAN activity等へ使用する
- ERRORはCAN timeout / failsafe / ICS異常等のエラー表示へ使用する

### Reason

WOBCのSTAT / ERROR構成を踏襲して診断性を確保する。青色LEDは暗所で眩しくなりやすいため採用しない。

---

## Dedicated test points

### Decision

専用テストポイントは以下の4点だけとする。

- TP_BAT+
- TP_3V3_LOGIC
- TP_5V_ICS
- TP_GND

CAN / ICS / I2C / WDI / shunt等は専用TPを設けず、コネクタまたは部品ランドから必要時に測定する。

### Reason

防湿・防滴を優先し、露出導体とコーティング処理箇所を増やさないため。最低限の電源診断能力のみ残す。

---

## 2026-10-03 — 整合性確認・追加決定

### Decision

- Main 3S input connectorは JST VH 2pin（BAT+ / GND）
- PCB外形は **60 × 60 mmを初期目標**とし、部品配置・大電流配線・放熱・コネクタアクセスに不足があれば必要方向へ拡張する
- Control-bus TVSは **SMAJ15A**
- CAN TVSは **Nexperia PESD2CANFD24V-T**
- AP63200用インダクタは **TDK SPM6530T-6R8M**
- INA226 Shunt値は Rudder 10 mΩ / Elevator 10 mΩ / 3.3V Logic 50 mΩで確定。具体MPNは固定しない
- 外部WDTは **TPS3820-33DBVR**
- Rudder / Elevator各サーボ枝に個別ヒューズは搭載しない
- サーボハーネスは VCC / GND / SIO の3本すべて **AWG20**
- USB Type-C shell / shieldは **330 Ω ∥ 0.1 µF** でPCB GNDへ接続する

### Reason

会話上の最新決定とGitHub文書の差分を解消し、確定事項と未決事項を明確に分離するため。

---

## 現時点の未決定事項

- 1 ozでのサーボ電源ポリゴン幅
- WDI kickのソフトウェア健全性条件
- ESP32-S3 antenna placement / keepoutの最終配置
- GPIO割当の最終ERC/strap確認
- Optional CAN CMCの具体MPN
- TPS2116周辺定数の最終確認
- Main power switchの具体型式
- JST VH基板側ヘッダの向き・具体MPN
- JST VH入力コネクタの実負荷温度・電圧降下検証
- KRS-5034HVの3S満充電12.6 V時の代表負荷試験


## 2026-10-05〜2026-10-12 — Cockpit設計・整合性レビュー・BBM

### 確定した変更

- CockpitはESP32-S3-WROOM-1-N16R8を直接実装する操舵専用基板。計測基板と分離する。
- 専用2S LiPo、AP63200、USB AP7361C-33、TPS2116主電源優先構成。
- ジョイスティックはRudder／Elevator各1個、基板コネクタも2個。
- 操作トリムはElevatorのUP／DOWNスイッチのみ。
- INA226を2個搭載し、降圧前と3.3 V負荷側の電圧・電流を測定する。
- Cockpit／Tail／Measurementは500 kbpsの同一CAN。Cockpit–Tail単独で操舵成立。
- CockpitとTailが両端終端。Measurementは短いスタブ・終端なし。
- CANはJST XA 4極、1=CANH、2=CANL、3=GND、4=NC。NCそのものが機械キーになるのではなく、4極ハウジングと他の3極の形状差で誤挿入を防ぐ。
- 共通GPIO: CAN TX/RX=4/5、TPS2116 ST=9、WDI=15、I2C SCL/SDA=16/17、USB=19/20、TCAN STB=40、ERROR/STAT=41/42、UART=43/44。
- Cockpit固有GPIO: ADC=6/7、Trim UP/DOWN=10/11。
- USB起動時のサーボ動作の可能性は許容仕様。追加ARM操作は今回の確定条件としない。
- CANプロトコルは確定範囲／候補／未決定範囲を共通文書へ集約し、具体IDとpayloadの凍結を後回しにする。
- 回路図確定前にBBM試験を実施。SSCI-110044 ×3を購入済み。

### 判断理由と制約

同一CANは配線・実装が単純だが、Measurement枝の物理短絡は操舵バスにも波及する。別バスは適切に分離すれば故障波及を抑えられる一方、追加ハード・ソフトの検証が必要。単純さだけで同一バスの方が安全と断定せず、BBMの故障注入結果と要求に基づいて再評価する。

### 未確定事項の保存

Buck周辺定数、USBシールド、INA226アドレス／Logicシャント／ALERT、PMOSの追加共通化はレビュー提案として保存し、採用済みと混同しない。
trim再同期、軸方向、CAN全payload、試験コード用リポジトリ名は未確定。

### 次の作業

[BBM試験計画](../tests/steering_bbm_test_plan.md) を実施して結果を仕様書へ戻す。試験コードもGitHubで管理する方針案だが、現時点では未作成・未実機検証。

---

## 2026-11-27 — サーボ電源の3S LiPo直結を維持

### Decision

- 基板上のICS変換回路が3S LiPo満充電時（12.6 V）の電源条件に耐えて正常動作することを前提に、KRS-5034HV本体は12.6 Vに耐えるものとして設計を進める。
- サーボ用DCDC（共通または各軸独立）は搭載しない。Rudder / Elevatorの3S LiPo直結、各枝のINA226による電流監視を維持する。
- ICS信号用電源は既存のAP7387-50SA-7による5 V、制御電源はAP63200による3.3 Vとする。

### Reason

従来の3S直結運用実績を踏まえ、サーボ本体の耐圧を設計仮定とする。サーボ用DCDCの追加に伴う重量、発熱、スイッチングノイズ、故障点の増加を避け、ICS変換回路と電源・信号経路の健全性確認を優先する。

### Constraints / Verification

- KRS-5034HVのメーカー公称動作電圧は9〜12 Vであり、12.6 Vでの使用はメーカー保証条件ではない。設計仮定は実機試験合格を意味しない。
- 12.6 V入力時の5V_ICS安定性、ICS SIO波形、電源OFF時の逆給電、サーボ負荷変動時の電圧降下・GND電位変動、回生時の電圧上昇を確認する。
- 既存の満充電・代表負荷・温度試験は削除せず、実機検証で問題が生じた場合は電源方式を再評価する。

---

## 2026-11-29 — ICS変換回路とサーボインターフェース回路図の作業進捗

### 採用方針・判断理由

- ICS送受信バッファはSN74LV1T125DBVR ×2（送信5 V、受信3.3 V）を維持する。秋月・DigiKey・LCSCでの共通調達部品への変更を検討したが、74AHC1G125の5 V駆動では3.3 V入力のHIGH保証が不足するため、調達性だけを理由に送信回路を複雑化しない。DigiKeyで購入する方針。前回の在庫情報は最新のリアルタイム在庫ではない。
- NOTゲートはSN74LVC1G04DBVRを基本とする。KiCadの作業図では同一ピン配置のSN74LVC1G14DBVを流用。実装型番・Value・BOMの整合は未確認。
- SOT-23-5で統一し、手はんだ・修理性を優先する。
- 作業図のNAND入力浮遊は反転ゲートへの変更により修正済み。ENの10 kΩプルダウンとRXの10 kΩプルアップを確認した。通常の3.3 V/5 V供給時、EN=LOWで受信、HIGHで送信する。TX/RXはMCU視点で命名し、交差させない。
- ラダー／エレベーターそれぞれの正電源に10 mΩシャントを挿入する既存方針を維持。2台のICS信号は共通、個別IDで識別。INA226で電流・電圧を測る作業図を作成した。

### レビュー提案（未確定・未反映を含む）

- TXに10 kΩプルアップを追加し、MCU起動時の入力浮遊を避ける。
- サーボ用シャントは2512、2 W、±1%以下、TCR ±50 ppm/℃以下の金属板系を選定目安とする。具体MPNは未定。
- VBUSはサーボ実端電圧と負荷電力を測る目的ならシャント負荷側へ移す。
- INA226差動入力フィルタとして各10 Ω直列と100 nF差動コンデンサを検討し、精度・過渡応答を検証する。ケルビン配線は既存確定事項。
- 共通電源・GND経路は10 A程度を検討目安とし、1 oz銅、コネクタ、実装温度を実機で検証する。
- 専用信号TPやサーボ枝の個別ヒューズ追加も会話中に提案されたが、既存の「専用TPは電源4点のみ」「各枝個別ヒューズなし」を変更する決定はしていない。

### 既存仕様との差分・未解決事項

- 作業図のアドレス：Elevator=0x40、Rudder=0x44。既存の確定仕様：Rudder=0x40、Elevator=0x41、Logic=0x44。Logicとの重複を防ぐため、既存割当への修正または全体割当の再決定が必要。現行仕様の確定表は維持する。
- VDDは3.3V_LOGICと想定。階層シートの接続・実ネットリストは未確認。
- 5V_ICS先行、3.3V_LOGIC先行、USB単独、リセット、電源OFF時のSIO、逆給電、意図しない送信・駆動を検証する。ENプルダウンのみで安全を保証しない。
- 送受信切替波形、2台同時接続、UART設定、JST XA実配列、電源過渡・12.6 V代表負荷、ERC、BBM、PCB配線を確認する。
- 今回は回路図画像レビュー段階であり、KiCadプロジェクトファイルの更新・試験合格・発注承認ではない。

現行仕様とピン接続表、進捗チェックは [Tail Control Board Specification](../specifications/tail_control_board_spec.md) を参照。


---

## 2026-11-29 — Tail電源シート更新・部品調達性・CAN変更

### 採用・作業図に反映済み

- 3.3 V BuckはTI LMR51420YDDCR。AP63200/AP63203/AP63301系の調達難を受け、DigiKey/LCSC双方の取扱いとTI製品選好を優先。旧AP63200の回路定数は適用しない。
- L1=SRP5030TA-3R3M（3.3 µH）、R11/R12=100 kΩ/22.1 kΩ、CB=100 nF、Cout=10 µF×2、EN=VINの作業図。
- ICS 5 V LDOはTPS7B6950DBVR。入出力各10 µF、制御枝から供給。GND pin 3/4の両方を接続する。USB LDOはAMS1117-3.3採用予定（メーカー固有の安定性・ESR・熱・ドロップアウト確認待ち）。
- TPS2116はVIN1（LiPo由来3.3 V）優先。PR1分圧180 kΩ/100 kΩ、MODE=VIN1、入力各1 µF、出力47 µF MLCC×4。VOUT pin 2/7接続は本人確認済み。STをMCUへ引き出す作業図。
- Tail CANトランシーバーはSN65HVD230へ変更（本人明示）。Rs=GND、Vref=NC、100 nFデカップリングの作業図。500 kbps Classic CANを維持。旧TCAN3413のSTB制御をTailへそのまま適用しない。Cockpit/MeasurementのIC変更は未決定。TVSとバス故障耐圧の整合は再確認。
- 制御枝はF1保持電流1.5 AのPTCを経由してBuckとICS LDOへ分配。基板上の15 A主PTCは最新作業図から削除。本人の主目的は初回通電時の設計・実装ミス対策。本番の保護撤去を安全と判断したものではない。
- 電源シートにINA226を3個：R15=5 mΩ（全バッテリー）、R16=10 mΩ（Buck出力）、R17=10 mΩ（MUX後ロジック）。R15のIN+/IN−を放電正方向に修正。3.3 V系の旧50 mΩから10 mΩへ変更し直列損失を低減。サーボ枝2個を維持するなら全5個。
- ICSバッファSN74LV1T125QDBVRQ1は調達代替候補。実装型番の最終確認は残る。

### 判断理由・未確定事項

- 初回通電はサーボを外して電流制限付き安定化電源を用いる。基板上主ヒューズなしでも共通入力配線/R15は無保護となるため、バッテリー直近の適切な遮断容量を持つハーネスヒューズを推奨。サーボ枝個別ヒューズ、本番時の保護構成、逆接PMOS/TVS/バルクの採否は未確定。旧仕様の保護部品が最新図にないことを「不要と決定」と解釈しない。
- INA226の作業図アドレスはU106=0x45、U107=0x41、U108=0x4F。U107は旧Elevator=0x41と衝突するので全5台を再割当。確定割当はまだ行わない。
- 188 µFは公称容量であり実効容量・USB突入電流・MUX切替時の最低電圧は実測する。公称2.8 V切替はESP32の無瞬断を保証しない。STのプルアップ、U8 pin 4、ケルビン配線、ローカルデカップリング、シャント定格、5 V OFF時ICS逆給電、12.6 Vサーボ定格外条件を確認する。
- 画像ベースのレビューとドキュメント更新のみ。KiCadソースの編集・ERC・PCB・BBM・実機検証・発注承認ではない。

現行作業仕様は [Tail Control Board Specification](../specifications/tail_control_board_spec.md) を参照。過去ログは歴史として残す。

---

## 2026-11-29 — Tailサーボの基板側XA 3極と3S直結を確定

- Rudder / Elevatorの基板側コネクタはJST XA 3極、サーボ側はKRS純正コネクタとする。接続経路にはサーボ側のより小型な純正コネクタが残るため、基板側だけの大型化では経路全体の制約は解消しないという判断による。
- KRS-5034HVの電源は3S LiPo直結（満充電12.6 V）とし、サーボ用DCDCは搭載しない。
- 回路図レビューはこの2点を確定条件として扱う。本人から見直しの指示があった場合に設計変更を検討する。代表負荷での温度・電圧降下・動作試験は採用構成の検証として継続する。

---

## 2026-11-29 — ICS変換のHi-Z定格・部分電源遮断再レビュー

### Decision（旧ICS送受信ICの採用判断を置換）

- SN74LV1T125QDBVRQ1はYのHi-Z/OFF時絶対最大4.6 Vに対してSIOの5 Vプルアップがあるため送信に使用しない。旧非Q1を含むLV1T125系へ戻すことも採用しない。3.3V側のNOTが無給電になる場合の旧/OE制御にも問題があった。
- TXをTXU0101DBVR、RXをSN74LVC1G125DBVRとする設計採用案。送信はVCCA=3.3V_LOGIC、VCCB=5V_ICS、OE=ICS_EN。受信はVCC=3.3V_LOGIC、/OE=ICS_EN。NOTを削除しIC2個とする。
- EN 10 kΩ pull-down、SIO 2.2 kΩ pull-up、RX 10 kΩ pull-upを維持。TX 10 kΩ pull-upを追加する案（TXU内蔵弱pull-downとUART idle HIGHへの対策）。TXUの各電源に100 nF、RXにも100 nF。
- TXUのHi-Z時推奨出力0–5.5 V、絶対最大6.5 V、Ioffと両電源分離機能、およびLVC1G125の5.5 V入力許容・VCC=0時Ioff最大±10 µAにより旧案の主要な定格問題を改善。正常時の論理極性とDBVピン配列はTI一次資料で確認。
- 最新画像はTXUへの変更とNOT削除を反映したもの。U5の型番変更、TXUデカップリング、TX pull-upは未反映。DigiKeyの掲載在庫は取得時点によって異なり、発注時に確認する。

### 発注・回路図凍結前の必須検証

- LVC1G125は非Schmitt入力で3.3 V時の入力遷移条件10 ns/V。実SIO波形で適合を確認し、満たさない場合はSchmitt受信方式へ再設計。115200 bpsという低速だけでは条件を免除できない。
- 5V_ICS OFF時、R9がサーボ側SIOから5Vレールへの逆給電経路となり得る（5 V差で約2.27 mA）。Ioffがあっても外付け抵抗は分離されない。サーボ・LDO・USB・両ロジック電源の全状態で測定、必要に応じ対策。RXの/OE LOWは受信待機仕様であり電源過渡時のHi-Z保証ではない。
- 近藤科学マニュアルに従い、電源投入時500 ms SIO HIGH、PWMINH=1の推奨設定、UART 8E1、送信完了直後のEN LOW、応答中の次送信禁止を検証する。送信FIFO空ではなく最終stop bit完了で切り替える。
- サーボ1台/2台、電源投入・遮断・瞬断・リセット、無給電サーボへの信号給電、代表負荷・実ハーネスでオシロ測定。既存の12.6 V使用はメーカー公称範囲外の設計仮定であり本変更で安全が保証されるものではない。
- 今回の確認は画像・データシートによる設計レビューであり実機試験、ERC、KiCad原本の更新、発注・飛行承認ではない。

一次資料・配線表・詳細判定条件は [Tail Control Board Specification](../specifications/tail_control_board_spec.md#ics-interface) を参照。過去ログは判断履歴として保持し、現行ICS仕様には適用しない。

## 2026-11-29 — BBM基板の発注方針変更

- 決定：操舵系のBBM基板は発注しない。
- 既に購入済みのモジュールおよび従来のBBM試験計画は履歴・参照資料として維持する。本決定は試験の省略、試験完了、本番基板の発注承認を意味しない。
- 発注しない理由および代替検証の詳細は未記録。

---

## 2026-11-30 — TailのICS受信側にシュミット入力を採用

- 受信側U4をSN74LVC1G97DBVR（SOT-23-6）へ切り替える方針。送信側U10はTXU0101DBVR。R9の5V_ICSへの2.2 kΩプルアップを使う。
- 旧受信ICの10 ns/V条件はSIOが抵抗だけで立ち上がる場合に総容量の影響を受ける。抵抗を小さくするとサーボと送信ICがLowを駆動するときの負荷が増えるため、受信側のヒステリシスで対応する。
- U4を `ICS_RX = ICS_SIG OR ICS_EN` に配線する。受信中はSIOをESP32へ渡し、送信中はESP32のRXをHIGHに保持する。ピン配線、デカップリング、実機確認項目は [Tail現行仕様](../specifications/tail_control_board_spec.md#ics-interface) に記載。
- 状態は設計方針の記録。KiCad原本・PCBへの反映、ERC、実ハーネスでの2台確認は今後の作業。


---

## 2026-11-30 — CANトランシーバとTVSの統一

### Decision

- Tailの2026-11-29 SN65HVD230採用方針を撤回し、Cockpitと **TCAN3413DR** に統一する設計方針。Measurementも同品を標準候補とする。
- CAN用TVSは旧PESD2CANFD24V-Tから **TI ESD2CANFD24DBZRQ1**（SOT-23、24 V、双方向2ch、AEC-Q101）に変更する。旧品のDigiKey在庫がないとの本人申告に基づく。発注時に在庫・単価を再確認する。
- TXD/STB各10 kΩ pull-up、VCC/VIO各100 nF＋共通10 µF、GPIO4/5/40、両端120 Ω、Classic CAN 500 kbpsを共通化する。CMCは初期実装なし。

### Reason

TCAN3413のTXD dominant timeout、広いコモンモード動作範囲、バス端子耐圧、起動時Standbyを重視する。TVSは調達性、低容量、パッケージ、端子耐圧との整合を考慮する。DTOは配線短絡等の物理故障を防ぐものではない。

### Status

設計資料への反映。KiCadへの反映、実装時のピン番号照合、長配線・サーボ負荷・故障注入試験、過渡保護の実機確認は別途必要。過去の判断記録は履歴として維持する。

現行仕様：[操舵CAN共通仕様](../specifications/steering_can_interface.md)。
