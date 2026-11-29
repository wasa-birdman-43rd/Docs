# Tail Control Board Specification

更新日: **2026-11-29**

テール操舵基板の**現行仕様**を管理する文書です。

設計判断の理由・比較経緯は `../decisions/electrical_design_decisions.md` を参照してください。

---

## 1. Purpose

本基板は鳥人間機テール部の操舵専用基板である。

主機能:

- CockpitからCANで操舵指令を受信
- Rudder / ElevatorのKRS-5034HVをICSで制御
- ICS実位置を取得
- 操舵指令・実位置・電流等を記録/送信
- Measurement Boardが不在・故障しても操舵を維持する

---

## 2. MCU / Firmware

| Item | Current specification |
|---|---|
| MCU | ESP32-S3-WROOM-1-N16R8 |
| Development | PlatformIO |
| RTOS | FreeRTOS |
| Task priority | CAN RX > Steering + ICS > CAN TX |

基本タスク:

- CAN RX
- Steering + ICS
- CAN TX

---

## 3. Servo / ICS

| Item | Current specification |
|---|---|
| Rudder servo | KRS-5034HV |
| Elevator servo | KRS-5034HV |
| Servo power | 3S LiPo direct（サーボ用DCDCなし） |
| Control protocol | Kondo ICS |
| Topology | 2 servos on same SIO bus, separate servo IDs |
| Position feedback | ICS readback |
| Board connector | JST XA 3pin per servo |
| Harness | Star from board to each servo; VCC/GND/SIO all AWG20 |

### サーボ電源とコネクタの確定方針（2026-11-29）

- Tail基板側はRudder・Elevatorとも **JST XA 3極**、サーボ側は **KRS純正コネクタ** を使用する。接続経路にはサーボ側のより小型な純正コネクタが残り、基板側だけを大型化しても経路全体の制約は解消しないため、基板側はXAを採用する。
- サーボ本体は **3S LiPo直結（満充電12.6 V、サーボ用DCDCなし）** とする。回路図レビューはこのコネクタ形式と給電方式を確定条件として行う。設計変更の検討は本人が明示的に再開した場合に行う。

- 基板上のICS変換回路が3S LiPo満充電時（12.6 V）の電源条件に耐え、正常動作することを前提とし、KRS-5034HV本体は12.6 Vに耐えるものとして設計を進める。
- サーボ用DCDCは搭載せず、既存の3S LiPo直結・各枝のINA226電流監視を維持する。ICS信号用5 VはTPS7B6950DBVRで生成（2026-11-29変更）し、12.6 VをSIOやロジック電源へ直接印加しない。
- 12.6 Vはメーカー公称動作電圧範囲（9〜12 V）外であり、上記は設計仮定であってメーカー保証・試験合格を意味しない。代表負荷での実機試験は残す。

### ICS interface — 2026-11-29 再レビュー（旧LV1T125構成を置換）

設計採用案：送信 TXU0101DBVR、受信 SN74LVC1G125DBVR。データシート上の定常電圧・ピン配置・論理極性を確認済み。受信入力エッジ、外部逆給電、実機動作は未検証のため回路図凍結・発注承認ではない。旧SN74LV1T125系（Q1含む）およびNOTゲート構成は採用しない。

| 項目 | 現行設計案 |
|---|---|
| TX U10 | TI TXU0101DBVR, SOT-23-6 |
| RX U5 | TI SN74LVC1G125DBVR, SOT-23-5 |
| TX VCCA / VCCB | 3.3V_LOGIC / 5V_ICS |
| RX VCC | 3.3V_LOGIC |
| R8 | ICS_EN → GND, 10 kΩ |
| R9 | ICS_SIG → 5V_ICS, 2.2 kΩ（逆給電検証条件付き） |
| R10 | ICS_RX → 3.3V_LOGIC, 10 kΩ |
| TX pull-up | ICS_TX → 3.3V_LOGIC, 10 kΩを追加する設計案（UART idle HIGH、TXU内蔵弱プルダウン対策、反映未確認） |
| Bypass | TX VCCA/VCCB各100 nF、RX VCC 100 nF、計3個、各ピン直近 |
| UART | 115200 bps、8E1、非反転、実サーボ設定と照合 |
| NOT gate | 不要 |

MCU視点でICS_TX=MCU出力、ICS_RX=MCU入力、ICS_EN=MCU出力。階層シートではTX/EN=Input、RX=Output。作業図の名称は TX/RX/EN と ICS_SIG。

| Pin | TXU0101DBVR (U10) | SN74LVC1G125DBVR (U5) |
|---:|---|---|
| 1 | VCCA = 3.3V_LOGIC | /OE = ICS_EN |
| 2 | GND | A = ICS_SIG |
| 3 | A = ICS_TX | GND |
| 4 | BY = ICS_SIG | Y = ICS_RX |
| 5 | OE = ICS_EN | VCC = 3.3V_LOGIC |
| 6 | VCCB = 5V_ICS | — |

フットプリント：`Package_TO_SOT_SMD:SOT-23-6` / `Package_TO_SOT_SMD:SOT-23-5`。

| EN（両電源正常時） | TX BY | RX Y |
|---|---|---|
| LOW | Hi-Z | SIO受信 |
| HIGH | SIO送信 | Hi-Z（R10でRXをHIGH保持） |

#### データシート確認・残存リスク

- 旧SN74LV1T125-Q1のHi-Z/OFF時Y絶対最大4.6 V（§5.1）に対しSIOは5 V。クランプ電流注記は通常動作保証でない。旧回路の継続使用は不可と判断。
- TXU0101はHi-Z時出力推奨0–5.5 V、Hi-Z/OFF時絶対最大6.5 V。片方の電源が100 mV未満または規定上の切断状態で他方が推奨範囲内なら出力Hi-Z。Ioff・電源分離機能あり（§5.1,5.3,7.1,7.3）。OEはHIGH有効で直接ENに接続。3.3 V→5 Vの定格試験条件ではA→B伝搬最大9 ns、B出力無効化最大36 ns（−40～125°C、§5.10）。R9によるLOW時負荷は約2.27 mAで、5 V系の推奨出力電流12 mA以内（他の負荷・過渡は別途検証）。
- SN74LVC1G125は3.0–3.6 V電源でVIH≥2 V、VIL≤0.8 V、入力推奨0–5.5 V。VCC=0、VI/VO=5.5 VでIoff最大±10 µA（§7.3,7.5）。受信側はMCUのRX専用でSIOを駆動しない。ENのプルダウンは受信待機を意図したものであり、RX出力の電源過渡中Hi-Zを保証しない（メーカーの/OEプルアップ推奨とは用途が異なる）。
- **RX入力エッジは設計凍結前の確認条件**：SN74LVC1G125は3.3 V±0.3 Vで入力遷移時間/電圧最大10 ns/V（§7.3）。R9のみで立ち上がる場合、例えばC=100 pFならRC=220 ns、10–90%約483 nsとなり、単純なUARTボーレート比較だけでは適合といえない。2台・実ハーネスでSIOの立上り/立下り、閾値付近の傾き、リンギングを測定。満たせない場合はシュミット受信段を追加するか、5V入力許容・Ioff付きSchmitt buffer（例SN74LVC1G17、常時受信なら自送信エコーをソフト処理）を再検討。代替の閾値/ピン/ファームウェアは別途確認。
- R9はICのIoff機能を迂回する。5V_ICS=0 Vでサーボ側がSIOを5 Vに駆動する場合は最大約2.27 mAの逆流経路になり得る。LDO出力逆給電、5Vレール浮上、無給電サーボへの信号給電、USB単独時のRX状態を確認。必要ならプルアップ給電の逆流防止・電源有効制御を設計し直す。部分電源遮断機能は基板全体の安全を保証しない。
- Firmware: EN=LOWを初期化時・待機時の既定とし、TXをUART idle HIGHに設定してからENをHIGHへ。最後のstop bitの物理送信完了を待ち、速やかにENをLOWへ戻す。FIFO空だけで切替えない。受信完了まで次の送信を禁止。5V_ICSが有効でない場合は送信を禁止する方法を検討。
- 近藤科学ICS3.5/3.6マニュアル2.9 p.11：電源投入時SIO HIGHを500 ms維持、実機の瞬断によるPWM移行防止にPWMINH=1推奨。両軸の設定を確認し、初期化・瞬断・復帰時のSIOを検証する。
- 基板上の5V_ICSと3.3V_LOGICは最新電源シートに従う。全投入/遮断順序、brownout、リセット、サーボ1台/2台・負荷時、SIO波形/電流/誤動作を確認。5 Vを超える過渡・GND差も確認する。
- 最新画像はU10のピン接続、R8/R9/R10およびNOT削除を確認済み。ただしU5はまだSN74LV1T125QDBVRQ1、U10の100 nF×2とTX pull-upは未反映。KiCad原本・ERC未確認。
- DigiKey掲載は両TI型番とも確認したが取得時点の異なる在庫表示があり、現時点の確実な在庫は未確認。発注直前に再確認する。

参考一次資料：
- [TI TXU0101 SCES940A](https://www.ti.com/lit/ds/symlink/txu0101.pdf) §4,5.1,5.3,5.5,5.10,7.1,7.3,8.4
- [TI SN74LVC1G125 SCES223T](https://www.ti.com/lit/ds/symlink/sn74lvc1g125.pdf) §6,7.1,7.3,7.5,9.1
- [TI SN74LV1T125-Q1 SCLS924A](https://www.ti.com/lit/ds/symlink/sn74lv1t125-q1.pdf) §5.1
- [近藤科学 ICS3.5/3.6 Software Manual 2.9](https://kondo-robot.com/w/wp-content/uploads/ICS3.5_3.6_SoftwareManual_2_9.pdf) pp.9–11

---

## 4. CAN

| Item | Current specification |
|---|---|
| Bitrate | 500 kbps |
| Physical scope | Cockpit / Tail / Measurementの同一バス |
| Physical endpoints | CockpitとTail |
| Termination | Cockpit 120 Ω有効、Tail 120 Ω常時実装、Measurement終端なし |
| Connector | JST XA 4pin |
| Pin signals | Pin 1 CANH / Pin 2 CANL / Pin 3 GND / Pin 4 NC |
| Harness | AWG24 CANH/CANL twisted pair + GND、Pin 4未配線 |
| Measurement branch | Cockpit付近から目標0.3 m以下の短いスタブ、切離し可能 |

CockpitとTailだけで操舵が成立し、Measurementの起動、応答、時刻同期は操舵成立条件にしない。Measurementの電源OFF、再起動、未接続状態でも操舵を継続する。Measurementの短絡故障は同一バスを停止させ得るため、結合試験で故障注入し、必要ならRev.2で別バス化を再検討する。

CANコネクタは他のXA 3pinコネクタとの誤挿入を防ぐためXA 4pinとし、Pin 4をNCのキー極として使用する。Pin 4は基板上でもハーネス上でも接続しない。

### CAN protocol status

共通の確定範囲と未決定範囲は [steering_can_interface.md](steering_can_interface.md) を正本とする。ID番号、全payload、endianness、flag割当などは未凍結であり、Cockpit仕様書の具体値は作業案として扱う。

現時点の共通範囲:

- 11-bit standard ID
- Node ID候補: Cockpit 1 / Tail 2 / Measurement 3
- 操舵指令: normalized int16_t、-10000 … +10000
- Cockpit command rate: approximately 50 Hz
- Timestamp synchronization from Cockpit: approximately 10 Hz
- Sequence: uint16_t
- CAN timeout initial value: 300 ms

Tail側でnormalized commandへtrim / clamp / asymmetric rangeを適用し、ICS commandへ変換する。

### Failsafe

- Initial CAN timeout: 300 ms
- Timeout後、最後に有効だったtrim positionへ約0.7 sでsmooth return
- CAN復帰後もrate-limited recovery
- Normal controlにはrate limitを掛けない

### Transceiver startup

- TailはSN65HVD230へ変更（本人決定、2026-11-29）。3.3 V、Classic CAN 500 kbps。
- TXD: GPIO4、RXD: GPIO5（従来候補維持）。RsはGND、VrefはNC、100 nFデカップリングの作業図。
- 旧TCAN3413のSTB制御はTailに適用しない。GPIO40の再割当は未決定。TXDの起動時レセシブ確保、CAN保護素子との耐圧整合、BBM・実機検証は未完了。

### Protection

- CAN TVS: **Nexperia PESD2CANFD24V-T**
- CMC: footprint provision only
- Initial assembly: CMC DNI, CANH/CANL each 0 Ω bypass

---

## 5. Main power

Input:

- 3S LiPo
- Full charge: 12.6 V

Main connector:

- JST VH 2pin
- BAT+ / GND

Distribution at battery input:

```text
3S LiPo
   |
 harness-side MAIN SW
   |
 JST VH
   |
   +-- Rudder branch
   +-- Elevator branch
   +-- Control branch
```

Main power switchは基板外ハーネス側に置く。

Servo high-current pathへ制御枝用逆接MOSFET / TVSを直列挿入しない。
最新作業図では基板上主ヒューズを省略。個別サーボ枝のヒューズの採否・本番実装は未確定（旧仕様は個別なし）。LiPo直近のハーネス用溶断ヒューズを推奨し、短絡遮断容量・配線定格で評価する。

---

## 6. Control branch protection

2026-11-29作業図：

- +BATT → F1（保持電流1.5 AのPTC、具体候補1812L150/24MR）→ +BATT_CTRL。
- +BATT_CTRLから3.3 V Buckと5 V ICS LDOへ並列給電。F1はサーボ電流を通さない。
- 基板上の15 A主PTCは作業図から削除。初回通電保護を主目的とする本人方針。初回はサーボ未接続、電流制限付き安定化電源を用いる。
- 旧案のTSM2309CX RFG PMOS、15 V G-Sクランプ、SMAJ15A TVS、220 µF入力バルクは最新画像に未実装。採否・定格の最終判断は未確定。保護が省略済み・不要と確定した意味ではない。
- PTCの故障電流定格・高温ディレーティング、LiPo短絡遮断、逆接、サージ、主シャントより上流の未保護区間を確認する。

---

## 7. 3.3V MAIN Buck

| Parameter | Current work-in-progress |
|---|---|
| IC | TI LMR51420YDDCR（採用決定、旧AP63200系から変更） |
| Input | +BATT_CTRL |
| Output | 公称3.315 V、R16前段 |
| Switching frequency | 1.1 MHz |
| Inductor | Bourns SRP5030TA-3R3M、3.3 µH（作業図） |
| FB upper / lower | R11 100 kΩ / R12 22.1 kΩ |
| CB | C10 100 nF、CB-SW間 |
| Local Cin | 10 µF + 100 nF（10 µFの表示・定格は原図/BOMで確認） |
| Cout | C11/C12 10 µF ×2 |
| EN | VIN直結 |
| Output shunt | R16 10 mΩ → VDD_LiPo |

DCバイアス・実装定格・高温・負荷過渡を確認する。KiCadのLMR51430シンボル流用時はValue/BOMをLMR51420YDDCRとする。

---

## 8. ICS 5V supply

TI TPS7B6950DBVR、5 V固定、入力40 V級、150 mA級。+BATT_CTRLから供給。C13/C14は各10 µF。出力ネットは作業図で+5V（USB VBUSとは独立。+5V_ICSへの改名を推奨）。DBVのGND pin 3/4は両方接続、pin 2 NC。pin 4のネットリスト確認が必要。熱設計上の実負荷は未測定。サーボ本体の電源ではない。

---

## 9. USB-C / USB power

Connector:

**HRO TYPE-C-31-M-12**

USB mode:

- USB 2.0 Device only

CC:

- CC1: 5.1 kΩ to GND
- CC2: 5.1 kΩ to GND

Data:

- D- -> ESP32-S3 GPIO19
- D+ -> ESP32-S3 GPIO20
- USBLC6-2SC6 ESD protection
- 22 Ω series resistor each
- Optional shunt capacitor footprints: initial NC

Power:

```text
USB 5V
  -> AMS1117-3.3（本人採用予定）
  -> VDD_USB
```

USB only powers logic. Servo power is never sourced from USB.

USB Type-C shell / shieldは **330 Ω ∥ 0.1 µF** でPCB GNDへ接続する。RCはコネクタ近傍へ配置する。

---

## 10. Power MUX

TPS2116DRLR、VIN1=VDD_LiPo、VIN2=VDD_USB、MODE=VIN1、PR1=R13 180 kΩ / R14 100 kΩ。VIN1優先、切替公称2.8 V（無瞬断保証なし）。C19/C20各1 µF、VOUT側C15–C18各47 µF MLCC（公称188 µF）。VOUT pin 2/7は本人接続確認済み、実ネットリスト未確認。R17 10 mΩ後段をVDDとする。STはGPIO9候補、オープンドレインのためVDDへのプルアップ要確認。USB単独・同時接続、実効容量、突入電流、AMS1117の実メーカーESR・ドロップアウト・熱を検証する。

---

## 11. Current monitoring

最新電源シートではINA226 ×3を追加・配置変更した。既存のサーボ枝各1個を維持する場合は合計5個となるため、全体台数・アドレスの最終割当を確認する。

| Channel | IC | Shunt | 作業図のA1/A0 | 7-bit address |
|---|---|---:|---|---|
| Battery total | U107 | R15 5 mΩ | GND / VDD | 0x41 |
| Buck output | U106 | R16 10 mΩ | VDD / VDD | 0x45 |
| Logic after MUX | U108 | R17 10 mΩ | SCL / SCL | 0x4F |

- R15はバッテリー→+BATTの共通経路、IN+をバッテリー側、IN−およびVBUSを負荷側へ修正済み（画像上）。
- R16/R17は旧50 mΩから10 mΩへ変更。電圧降下を抑制。R17より上流からU108のVSを供給しているため、その自己消費はR17計測外。U106/U107のVSはVDD。
- U107 0x41は旧Elevator確定アドレスと衝突する。全体のアドレス割当を再確定するまで発注不可。作業図の他シートの設定とも照合する。
- INA226のシャント入力レンジ±81.92 mV、5 mΩで約16.38 A、10 mΩで約8.19 A。R15の15 A時損失1.125 W。ケルビン配線、定格・熱・共通経路電流・サージを確認。
- SDA/SCL shared、プルアップ各4.7 kΩ to VDD（従来方針、バス全体で確認）、ALERT未使用、100 nFデカップリング。
- 3.3 V電源停止時にバッテリー側入力が残る条件と逆給電を検証する。

### Servo interface schematic progress（2026-11-29）

- KiCad作業図で、各サーボの正電源に10 mΩシャントを個別に直列配置。IN+は電源側、IN−はサーボ側。2台のICS_SIGは共通、GNDも共通。
- U901/U902のVSはVDD（3.3V_LOGICを想定）、10 µF + 100 nFのデカップリングを各ICに配置済み。ALERTはNC。
- 作業図のJ2 Elevator/J3 Rudderは Pin 1=ICS_SIG、Pin 2=各シャント後段のServoPower、Pin 3=GND。JST XA実ハーネスとの照合は未実施。
- **既存確定I2Cアドレスとの不一致あり**：作業図U901 ElevatorはA1/A0=GND/GND（0x40）、U902 RudderはVDD/GND（0x44）。既存仕様はRudder=0x40、Elevator=0x41、Logic=0x44。作業図をそのまま3台へ拡張するとLogicと衝突する。既存仕様を維持する場合はElevator A1=GND/A0=VDD、Rudder A1=A0=GND、Logic A1=VDD/A0=GNDとする。アドレス変更は未承認。
- 作業図のVBUS（pin 8）はシャント前段。実際のサーボ端電圧・負荷電力計測を目的とする場合、シャント後段（IN−側の負荷電源ノード）へ移動を推奨。反映未確認。
- INA226入力差動フィルタ案：IN+/IN−のセンス線に各10 Ω、IC側のIN+–IN−間に100 nF。VBUSはフィルタ抵抗後のセンス線でなく負荷電源ノードへ接続。精度・過渡応答を実機で確認し採否決定。反映未確認。
- サーボ用シャントの選定目安：10 mΩ、2 W、±1%以下、TCR ±50 ppm/℃以下、2512金属板系。具体MPN未定。INA226の±81.92 mVレンジに対し約±8.19 A、3.9 A想定で39 mV/約0.152 W。分解能相当は0.25 mA（実測精度とは別）。
- 2台合計7.8 A（各3.9 A想定）、共通経路10 A程度を検討目安とする。1 oz銅と採用済みハーネス・コネクタの電圧降下と温度を代表負荷で確認する。個別ヒューズなし／専用TP最小限という既存確定方針は変更しない。
- 参考：[TI INA226 datasheet](https://www.ti.com/lit/ds/symlink/ina226.pdf)。

---

## 12. Reset / Watchdog

Buttons:

- BOOT
- RESET

External watchdog:

**TPS3820-33DBVR**

Current plan:

- WDI -> GPIO15
- WDI-GND 1 kΩ footprint present but **DNP**
- During boot / flashing: WDI remains High-Z
- After application initialization: GPIO15 becomes output and watchdog kicking starts

Watchdog kick condition in firmware is TBD. It must not be a meaningless unconditional heartbeat if steering tasks have failed.

---

## 13. GPIO allocation

Current assignment / candidate:

| GPIO | Function | Status |
|---:|---|---|
| 0 | BOOT | Fixed use |
| 4 | CAN_TX | Candidate |
| 5 | CAN_RX | Candidate |
| 6 | ICS_TX | Candidate |
| 7 | ICS_RX | Candidate |
| 8 | ICS_EN | Candidate |
| 9 | TPS2116_ST | Candidate |
| 15 | WDI | WOBC-aligned |
| 16 | I2C_SCL | WOBC-aligned |
| 17 | I2C_SDA | WOBC-aligned |
| 19 | USB_D- | Native USB |
| 20 | USB_D+ | Native USB |
| 40 | 旧TCAN_STB | Tailでは未割当候補（SN65HVD230変更） |
| 41 | ERROR LED | WOBC-aligned |
| 42 | STAT LED | WOBC-aligned |
| 43 | Debug UART TX reserve | Reserved |
| 44 | Debug UART RX reserve | Reserved |

GPIO3 / GPIO45 / GPIO46等のstrap-related pinsは主要機能に使用しない方針。

Final assignmentはschematic freeze前にESP32-S3 strapping / boot / USB / JTAG条件を再確認する。

---

## 14. LEDs

| LED | Color | Drive | Purpose |
|---|---|---|---|
| PWR | Green | 3.3V_LOGIC direct | Logic power present |
| STAT | Green | GPIO42 | Heartbeat / communication activity |
| ERROR | Red | GPIO41 | Error / failsafe indication |

Blue LEDは使用しない。

STATはCAN trafficに応じたactivity表示を含めるが、高頻度通信をそのまま駆動せず、人が視認できるblinkへ整形する。

---

## 15. Dedicated test points

専用TPは最小限とする。

- TP_BAT+
- TP_3V3_LOGIC
- TP_5V_ICS
- TP_GND

以下には専用TPを設けない。

- CANH / CANL
- ICS_SIG
- I2C
- WDI / RESET
- INA226 shunt sense

必要時はコネクタまたは部品ランドから測定する。

本番機では防湿処理を前提とする。

---

## 16. PCB

| Item | Current specification |
|---|---|
| Layer count | 4 layers |
| Copper weight | 1 oz |
| Board thickness | 1.2 mm |
| Mounting holes | M3 ×4, NPTH, GND non-connected |
| Size target | **60 × 60 mm initial target; expand only if layout requires** |

### Layer stack

| Layer | Purpose |
|---|---|
| L1 | Components / Signal |
| L2 | Solid GND |
| L3 | Power + Low-speed signal |
| L4 | Signal + Power |

### Layout priority

1. Servo high-current path
2. Buck hot-loop minimization
3. Continuous GND reference
4. USB D+/D- routing
5. CAN pair routing
6. ESP antenna keepout
7. ESD close to connectors
8. Separate switching node from CAN / ICS / USB
9. Short low-impedance decoupling loops
10. Repairability / connector accessibility

---

## 17. Connectors

| Function | Connector |
|---|---|
| Main 3S input | JST VH 2pin |
| Rudder | JST XA 3pin |
| Elevator | JST XA 3pin |
| CAN | JST XA 4pin（Pin 4 NC） |
| Programming / debug | USB Type-C |

External connectors should generally be placed at board edges. Exact edge assignment is layout-driven.

---

## 18. Open hardware items

- Servo power copper width / polygon geometry
- TPS2116 peripheral constants final check
- ESP32-S3 antenna placement / keepout
- GPIO final review
- Optional CAN CMC exact part
- Main power switch exact part
- JST VH board-header orientation / exact MPN
- JST VH actual current / temperature / voltage-drop validation
- ICS変換回路の12.6 V入力条件における耐圧・5V_ICS安定性・SIO電圧・GND電位変動・電源OFF時の逆給電確認
- KRS-5034HV operation at full 3S 12.6 V under representative load（設計仮定の検証）
- Watchdog kick condition in firmware

---

## 19. Verification checklist

### Before schematic freeze

- Voltage rating of all parts
- Absolute maximum ratings
- Pin assignment / strapping pins
- USB pins
- WDI / reset
- CAN TX/RX
- ICS UART/SIO
- ESP antenna keepout
- Connector pinout
- INA226 power-off condition
- PMOS orientation / body diode
- TVS polarity / clamp path

### First power-up

1. Servo disconnected
2. Current-limited supply
3. CONTROL_BAT
4. 3.3V_MAIN
5. 5V_ICS
6. USB power
7. TPS2116
8. ESP boot
9. TPS3820
10. CAN
11. ICS interface
12. One servo
13. Two servos

### Before flight

- 12.6 V full-charge test（5V_ICS、SIO波形、電源過渡・回生時の電圧上昇、発熱を確認）
- Two-servo representative high-load test
- Servo connector / VH temperature and voltage-drop test
- CAN long-harness test
- USB + main power simultaneous test
- Watchdog fault injection
- Brownout test
- CAN timeout / failsafe test
- Thermal test
- Continuous operation test
- Moisture protection / coating inspection


## 20. BBM移行と共有条件（2026-10-12）

[BBM試験計画](../tests/steering_bbm_test_plan.md) に沿い、回路図確定前に2ノード通信から段階検証する。SSCI-110044 ×3を購入済み。
USBでCockpitが起動し、CAN接続・Tailサーボ電源ONの場合にサーボが動く可能性は許容仕様。USB自体からサーボ電源は供給しない。
共通CANのID／payloadとtrim再同期は未凍結。BBM試験結果を本仕様へ反映してから基板設計を確定する。

---

## 21. 2026-11-29 — 回路図レビュー進捗

ステータス：ICS変換部と2軸サーボ電流計測部のKiCad作業図を画像でレビュー済み。KiCadソース、ERC、PCBレイアウト、BBM/実機試験は今回未確認。回路図凍結／発注可否は未確定。

- [x] ICS送受信バッファの接続と電源の作業図確認
- [x] 最新作業図でTXU0101へ変更しNOTゲートを削除（旧回路は廃止）
- [x] ENプルダウン・RXプルアップ確認（TXU0101のデカップリングは未反映）
- [x] 2軸独立シャントとINA226の基本配線確認
- [ ] U5をSN74LVC1G125DBVRへ変更、U10のデカップリング100 nF×2を追加、Value/BOM照合
- [ ] RX入力の10 ns/V条件を実ハーネスで検証、必要に応じてSchmitt受信段へ変更
- [ ] R9による逆給電・500 ms SIO HIGH・PWMINH・電源シーケンス確認
- [ ] TX 10 kΩプルアップを反映
- [ ] I2Cアドレスを既存仕様と整合、全3台のアドレス確認
- [ ] VBUS位置と入力フィルタの採否・反映
- [ ] コネクタ配列・シャントMPN・Kelvin配線・大電流経路・温度の確認
- [ ] 3.3V/5V/サーボ電源の全投入遮断順序・USB単独・リセット時のSIO、逆給電・意図しない駆動の検証
- [ ] UART送受信切替タイミング、信号衝突、2台接続試験
- [ ] ERC・BBM・代表負荷試験

専用信号TP追加や個別ヒューズ追加は今回のレビュー提案に留まり、既存の不採用方針を上書きしない。


## 22. 2026-11-29 — 電源シート作業図レビュー（最新）

画像レビュー段階。KiCad原本・ERC・PCB・実機未確認。R15極性修正、R16/R17 10 mΩ、制御用F1でBuck/LDO共通保護、主PTC削除、TPS2116の入力1 µF×2・出力47 µF×4を確認。未決事項は上記各節。回路図配置案：左上にJ4/R15/U107、左中段にF1、中央上段にBuck/R16/U106、中央中段に5 V LDO、下段左からUSB電源入力・TPS2116・R17/U108・VDDを並べ、電源方向を左→右へ統一。各INA226は対応シャント直下、共通I2Cはラベルで接続。設計凍結・本番安全の承認ではない。
