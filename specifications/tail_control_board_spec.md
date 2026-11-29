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

### Servo power design assumption（2026-11-27）

- 基板上のICS変換回路が3S LiPo満充電時（12.6 V）の電源条件に耐え、正常動作することを前提とし、KRS-5034HV本体は12.6 Vに耐えるものとして設計を進める。
- サーボ用DCDCは搭載せず、既存の3S LiPo直結・各枝のINA226電流監視を維持する。ICS信号用5 VはAP7387-50SA-7で生成し、12.6 VをSIOやロジック電源へ直接印加しない。
- 12.6 Vはメーカー公称動作電圧範囲（9〜12 V）外であり、上記は設計仮定であってメーカー保証・試験合格を意味しない。代表負荷での実機試験は残す。

### ICS interface

- SN74LV1T125系3-state bufferを基本とする
- MCU side: 3.3 V
- ICS side: 5 V
- ICS_SIG pull-up: 2.2 kΩ to 5V_ICS
- EN_INで送受信方向を制御
- 各ロジックICに0.1 µF decoupling
- 送受信バッファは TI SN74LV1T125DBVR ×2 を維持（代替品への変更なし）。送信側5V_ICS、受信側3.3V_LOGIC。
- 反転ゲートの購入型番は SN74LVC1G04DBVR を基本とし、KiCadではピン互換の SN74LVC1G14DBV シンボルを流用した作業図を作成済み。Value/BOMを実装型番へ修正すること。実際に1G14を採用するかは未決定。全IC SOT-23-5。
- MCU視点の信号名を使用する：ICS_TX = MCU出力、ICS_RX = MCU入力、ICS_EN = MCU出力（作業図では TX / RX / END）。階層シート視点ではTX/ENはInput、RXはOutput。
- ICS_EN = LOW：送信バッファHi-Z、受信バッファ有効。HIGH：送信有効、受信Hi-Z。
- ICS_ENの10 kΩプルダウンおよびICS_RXの10 kΩプルアップ（3.3V_LOGIC）は作業図に反映済み。ICS_TXの10 kΩプルアップは追加推奨・反映未確認。
- UART設定の作業案：115200 bps、8E1（実機設定との一致を確認する）。
- 5V_ICSのみ先に立ち上がった場合の送信側/OE不定、USBのみで3.3V_LOGICが生きる場合の逆給電・SIO状態は未解決／要検証。ENプルダウンだけで全電源状態の安全を保証しない。

#### ICS converter pin assignment（作業図 2026-11-29）

| Pin | U4 TX: SN74LV1T125 | U5 RX: SN74LV1T125 | U7 inverter: SN74LVC1G04/14 |
|---:|---|---|---|
| 1 | /OE = inverted ICS_EN | /OE = ICS_EN | NC |
| 2 | A = ICS_TX | A = ICS_SIG | A = ICS_EN |
| 3 | GND | GND | GND |
| 4 | Y = ICS_SIG | Y = ICS_RX | Y = U4 /OE |
| 5 | 5V_ICS | 3.3V_LOGIC | 3.3V_LOGIC |

KiCadフットプリント：`Package_TO_SOT_SMD:SOT-23-5`。作業図のU7はNAND入力未接続の旧案から反転ゲートへ修正済み。TX/RXの交差接続は不要。
DigiKeyでTI純正品を調達する方針（前回参照在庫は旧情報であり、発注時の現行在庫は再確認する）。
参考：[近藤科学 ICS3.5/3.6 Software Manual](https://kondo-robot.com/w/wp-content/uploads/ICS3.5_3.6_SoftwareManual_2_6.pdf#page=9)、[TI SN74LV1T125](https://www.ti.com/lit/ds/symlink/sn74lv1t125.pdf)、[TI SN74LVC1G04](https://www.ti.com/lit/ds/symlink/sn74lvc1g04.pdf)。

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

- TCAN3413 TXD: GPIO4
- TCAN3413 RXD: GPIO5
- TCAN3413 STB: GPIO40
- STBは10 kΩ pull-upで起動時Standby
- TWAI初期化と受信キュー準備完了後にGPIO40をLowとしてNormalへ移行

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
Rudder / Elevator各枝に個別ヒューズは搭載しない。

---

## 6. Control branch protection

```text
3S
 |
1812L110/33MR PTC
 |
TSM2309CX RFG PMOS reverse protection
 |  Gate pull-down: 10 kΩ
 |  Gate-Source Zener: 15 V
 |
CONTROL_BAT
 |
 +-- SMAJ15A -> GND
 |
 +-- AP63200 -> 3.3V_MAIN
 |
 +-- AP7387-50SA-7 -> 5V_ICS
```

### PTC

**Littelfuse 1812L110/33MR**

- Hold: 1.1 A
- Trip: approximately 1.95 A
- Max voltage: 33 V
- Package: 1812
- Control branch only

### Reverse-polarity PMOS

**Taiwan Semiconductor TSM2309CX RFG**

- P-channel
- VDS: -60 V
- VGS absolute max: ±20 V
- ID: -3.1 A class
- RDS(on): 190 mΩ max @ VGS=-10 V
- Package: SOT-23

Connection:

- Drain: upstream / battery side
- Source: downstream / CONTROL_BAT side
- Gate pull-down: 10 kΩ to GND
- Gate-Source clamp: 15 V Zener, Cathode=Source / Anode=Gate
- Zener family: BZT52C15 class

### TVS

**SMAJ15A**, unidirectional

- VRWM: 15 V
- VBR: approximately 16.7–18.5 V
- VC: approximately 24.4 V class
- Placement: CONTROL_BAT to GND, downstream of PTC and PMOS

### Input bulk

- 220 µF / 25 V
- ceramic bulk/local decoupling in parallel

---

## 7. 3.3V MAIN Buck

Buck:

**AP63200WU-7**

| Parameter | Value |
|---|---|
| Input | CONTROL_BAT |
| Output | 3.3 V |
| Switching frequency | 500 kHz |
| Inductor | **TDK SPM6530T-6R8M, 6.8 µH** |
| Inductor Isat | 4 A class |
| Inductor DCR | approximately 53 mΩ |
| FB upper | 196 kΩ, 1% |
| FB lower | 62 kΩ, 1% |
| Cff | 100 pF |
| Cbst | 100 nF |
| Local Cin | 10 µF ceramic + 0.1 µF |
| Cout | 22 µF ×2 ceramic |
| EN | Autostart |

Inductorはshielded type。採用品は **TDK SPM6530T-6R8M**。

---

## 8. ICS 5V supply

Adopted LDO:

**Diodes Incorporated AP7387-50SA-7**

- Fixed 5.0 V
- SOT-23
- Vin: 5–60 V class
- Iout: 150 mA class
- Source: CONTROL_BAT

Local capacitors:

- Cin: **1 µF ceramic**
- Cout: **10 µF ceramic, X5R/X7R**

用途はICS interfaceのみ。Servo本体電源には使用しない。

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
  -> AP7361C-33E-13
  -> 3.3V_USB
```

USB only powers logic. Servo power is never sourced from USB.

USB Type-C shell / shieldは **330 Ω ∥ 0.1 µF** でPCB GNDへ接続する。RCはコネクタ近傍へ配置する。

---

## 10. Power MUX

Main:

```text
3S -> AP63200 -> 3.3V_MAIN
```

Backup:

```text
USB 5V -> AP7361C-33E-13 -> 3.3V_USB
```

MUX:

**TPS2116**

Priority:

- 3.3V_MAIN preferred
- 3.3V_USB backup

Output:

**3.3V_LOGIC**

TPS2116 ST outputはESPで取得する方向。GPIO9をcurrent candidateとする。

---

## 11. Current monitoring

INA226 ×3:

| Channel | Address | Shunt |
|---|---:|---:|
| Rudder | 0x40 | 10 mΩ |
| Elevator | 0x41 | 10 mΩ |
| 3.3V Logic | 0x44 | 50 mΩ |

Shunt値は上記で確定。Shunt抵抗の具体MPNは固定せず、必要な抵抗値・定格・精度・サイズを満たすものを実装時に選定する。

### Placement

Servo:

```text
Battery / branch protection
  -> shunt
  -> servo
```

Logic:

```text
3.3V_MAIN --\
             > TPS2116 -> 50mΩ shunt -> 3.3V_LOGIC loads
3.3V_USB  --/
```

Logic INA226 therefore measures actual 3.3V logic current regardless of selected source.

ICS 5V current is not included in the Logic current value.

### Interface

- INA226 VS: 3.3V_LOGIC
- SDA/SCL shared
- SDA pull-up: 4.7 kΩ to 3.3V_LOGIC
- SCL pull-up: 4.7 kΩ to 3.3V_LOGIC
- ALERT: unused in first revision
- Shunt sense routing: Kelvin

### Servo interface schematic progress（2026-11-29）

- KiCad作業図で、各サーボの正電源に10 mΩシャントを個別に直列配置。IN+は電源側、IN−はサーボ側。2台のICS_SIGは共通、GNDも共通。
- U901/U902のVSはVDD（3.3V_LOGICを想定）、10 µF + 100 nFのデカップリングを各ICに配置済み。ALERTはNC。
- 作業図のJ2 Elevator/J3 Rudderは Pin 1=ICS_SIG、Pin 2=各シャント後段のServoPower、Pin 3=GND。JST XA実ハーネスとの照合は未実施。
- **既存確定I2Cアドレスとの不一致あり**：作業図U901 ElevatorはA1/A0=GND/GND（0x40）、U902 RudderはVDD/GND（0x44）。既存仕様はRudder=0x40、Elevator=0x41、Logic=0x44。作業図をそのまま3台へ拡張するとLogicと衝突する。既存仕様を維持する場合はElevator A1=GND/A0=VDD、Rudder A1=A0=GND、Logic A1=VDD/A0=GNDとする。アドレス変更は未承認。
- 作業図のVBUS（pin 8）はシャント前段。実際のサーボ端電圧・負荷電力計測を目的とする場合、シャント後段（IN−側の負荷電源ノード）へ移動を推奨。反映未確認。
- INA226入力差動フィルタ案：IN+/IN−のセンス線に各10 Ω、IC側のIN+–IN−間に100 nF。VBUSはフィルタ抵抗後のセンス線でなく負荷電源ノードへ接続。精度・過渡応答を実機で確認し採否決定。反映未確認。
- サーボ用シャントの選定目安：10 mΩ、2 W、±1%以下、TCR ±50 ppm/℃以下、2512金属板系。具体MPN未定。INA226の±81.92 mVレンジに対し約±8.19 A、3.9 A想定で39 mV/約0.152 W。分解能相当は0.25 mA（実測精度とは別）。
- 2台合計7.8 A（各3.9 A想定）、共通経路10 A程度を検討目安とする。1 oz銅の電圧降下・温度・コネクタ許容電流の確認が必要。個別ヒューズなし／専用TP最小限という既存確定方針は変更しない。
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
| 40 | TCAN_STB | Shared core; boot-time Standby |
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
- [x] NAND入力浮遊を反転ゲートに修正
- [x] ENプルダウン・RXプルアップ・各ICデカップリングの作業図確認
- [x] 2軸独立シャントとINA226の基本配線確認
- [ ] U7の実装型番とKiCad Value/BOMの一致
- [ ] TXプルアップの採否・反映
- [ ] I2Cアドレスを既存仕様と整合、全3台のアドレス確認
- [ ] VBUS位置と入力フィルタの採否・反映
- [ ] コネクタ配列・シャントMPN・Kelvin配線・大電流経路・温度の確認
- [ ] 3.3V/5V/サーボ電源の全投入遮断順序・USB単独・リセット時のSIO、逆給電・意図しない駆動の検証
- [ ] UART送受信切替タイミング、信号衝突、2台接続試験
- [ ] ERC・BBM・代表負荷試験

専用信号TP追加や個別ヒューズ追加は今回のレビュー提案に留まり、既存の不採用方針を上書きしない。
