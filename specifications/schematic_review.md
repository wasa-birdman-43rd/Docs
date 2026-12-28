# コックピット・テールの回路図照合

> **2026-12-17追記**：以下の照合時点からCANコネクタの1番と2番を入れ替えた。現行の[共通仕様](steering_can_interface.md)は1番がCANL、2番がCANH。

2026-11-30に [Hardの `32679ef`](https://github.com/wasa-birdman-43rd/Hard/tree/32679ef7a74073fea1e1d20c7c4dff83a5a65707) のKiCadソースを照合した。表の「回路図」は、このコミットに描かれている部品・接続を示す。確認範囲はソースの読取り。ERC・基板レイアウト・実機の確認は今後の作業である。

- [テール](#テール)
- [コックピット](#コックピット)
- [次回の照合](#次回の照合)

<a name="tail"></a>

## テール

**2026-12-23追記：** [テール仕様 v1.1](tail_control_board_spec.md) を、Hard `feature/Tail` `3488f5b` の実回路に合わせた。**現在の回路はテール仕様を見る。** 以下は `32679ef` の時点の照合の記録で、参照番号も旧番号である（対応は [テール仕様 §19.2](tail_control_board_spec.md#192-旧参照番号との対応)）。

**2026-11-30追補：** 以後の設計方針はTCAN3413DRとESD2CANFD24DBZRQ1に統一する。以下の表の回路図欄は照合対象コミットのままとし、最新作業図への反映は未照合。

| 項目 | 仕様・設計方針 | 回路図 `32679ef` | 確認事項 |
| --- | --- | --- | --- |
| ICS受信 | U4をSN74LVC1G97DBVR（6ピン）に変更 | U4はSN74LVC1G125DBVR（5ピン）。送信U10はTXU0101DBVR | U4の変更待ち。変更後に端子配列・実ハーネスでのSIO波形・UART受信を確認 |
| CAN | TCAN3413DR、GPIO40 STB、TVS ESD2CANFD24DBZRQ1。XA 4極で1=CANH、2=CANL、3=GND、4=NC。120 Ω常設 | U2はSN65HVD230、Rs=GND／Vref=NC。J1のピン配列、R10 120 Ωは一致。J1のフットプリントは未割当。TVS・CMCは図中に見当たらない | U2変更、VIO/STB接続、TXD/STB プルアップ、デカップリング、TVS追加、コネクタ型番を確認 |
| 主電源・制御枝 | 3S入力、サーボと制御枝を分岐。制御枝のF1で降圧回路とICS LDOを保護 | J4→R15→`+BATT`から分岐。F1の先からU6とU8へ給電。F1の値欄は `Polyfuse` | F1の定格・型番、およびハーネス側保護の構成を確認 |
| 降圧回路スイッチ | 仕様書の旧案はENをVIN直結。主電源スイッチはハーネス側 | SW3 `Buck_SW` はU6のENを開閉し、R23 100 kΩがENをGNDへ引く。F1直後のU8にはSW3を経由せず給電 | SW3とハーネス側主電源スイッチの役割を確認。サーボ電源や5V_ICSの遮断条件は別に扱う |
| 3.3 V／5 V・電源切替 | LMR51420YDDCR、TPS7B6950DBVR、TPS2116。旧ST候補はGPIO9 | U6/U8/U9の型番は一致。U8 3/4番ピンは両方GND、U9のVOUT 2/7番ピンは同一ネット。STはR22 10 kΩでVDDへプルアップしGPIO21へ接続 | STのGPIOを確定し、ファームウェア定義を合わせる。MUX切替とUSB単独時は実機確認 |
| USB | AMS1117-3.3、シールド330 Ω ∥ 0.1 µF。USBコネクタとESD素子は仕様書に型番記載 | USB LDOとシールドRCは一致。USB1のフットプリントは `WOBCLibrary:USB_C_TYPEC-301S-ACP16X7`、ESDはD1〜D3の個別5 V素子 | 採用コネクタの端子・フットプリント対応、ESD素子の型番を確認 |
| サーボ枝 | 基板側XA 3極、サーボ側KRS純正、3S直結。個別保護の最終実装は未確定 | エレベーターの `J2 Elevator`、ラダーの `J3 Rudder` とも1=ICS_SIG、2=正電源、3=GND。シャント後にF2/F3があり、各INA226のVBUSはPTCの後段。J2/J3のフットプリントは未割当 | F2/F3の採否・定格、XA実ハーネスのピン配列を確認 |
| INA226 | 5チャネルの機能別アドレスを確定する | 電源3個とサーボ2個が同じI²Cに接続。下表の5アドレスは回路図上重複なし。SCL/SDAのプルアップはR5/R7各5.1 kΩ（仕様書の従来値は4.7 kΩ） | 旧アドレス表をそのまま使うと割当が食い違う。全5台の割当とプルアップ値を確認 |

| 回路図上の計測対象 | IC | A1 / A0 | 7ビットアドレス |
| --- | --- | --- | --- |
| エレベーター | U901 | GND / GND | `0x40` |
| バッテリー全体 | U107 | GND / VDD | `0x41` |
| ラダー | U902 | VDD / GND | `0x44` |
| 降圧回路の出力 | U106 | VDD / VDD | `0x45` |
| MUX後ロジック | U108 | SCL / SCL | `0x4F` |

旧3チャネル案では `0x40` をラダー、`0x41` をエレベーター、`0x44` をロジック電源に割り当てていた。表の値は [TI INA226データシートのアドレス表](https://www.ti.com/lit/ds/symlink/ina226.pdf) と回路図のA1/A0から読み取った値で、ファームウェアへの採用状態は未確定。12.6 V満充電時のサーボ動作や保護は [テール仕様の試験項目](tail_control_board_spec.md#16-検証項目) を参照。

**照合先**  
[設計仕様](tail_control_board_spec.md) ／ [親回路図](https://github.com/wasa-birdman-43rd/Hard/blob/32679ef7a74073fea1e1d20c7c4dff83a5a65707/Tail/Tail.kicad_sch) ／ [ESP32・CAN・USB](https://github.com/wasa-birdman-43rd/Hard/blob/32679ef7a74073fea1e1d20c7c4dff83a5a65707/Tail/ESP32Core.kicad_sch) ／ [電源](https://github.com/wasa-birdman-43rd/Hard/blob/32679ef7a74073fea1e1d20c7c4dff83a5a65707/Tail/Power.kicad_sch) ／ [ICS](https://github.com/wasa-birdman-43rd/Hard/blob/32679ef7a74073fea1e1d20c7c4dff83a5a65707/Tail/ICS.kicad_sch) ／ [サーボ](https://github.com/wasa-birdman-43rd/Hard/blob/32679ef7a74073fea1e1d20c7c4dff83a5a65707/Tail/Servo.kicad_sch)

<a name="cockpit"></a>

## コックピット

2026-12-18に [設計仕様v1.1](cockpit_control_board_spec.md) を確定した。KiCadの回路図・PCBは、Tail `db9ee20` の回路図を複製し（2026-12-28に `59cfcb4` から変更。[決定](../decisions/records/2026-12-28_cockpit-ref-numbers.md)）、仕様の [§2.2の差分表](cockpit_control_board_spec.md#22-回路図シート構成とtailとの差分) に従って作成する。

Hardの `Cockpit/` にある既存の作業シート（`32679ef` 時点の `ESP32Core.kicad_sch`・`Power.kicad_sch`）は旧Tailのコピー（3S表記、SN65HVD230、ICS用5 V LDOなど）で、v1.1とは合わないため使わない。親回路図への階層シートの登録もまだ無い。

| 項目 | 設計仕様v1.1 | 既存の作業シート `32679ef` |
| --- | --- | --- |
| 入力電源・保護 | 2S LiPo、PTC → PMOS DMP3056L → SMBJ14A → 10 mΩ | `Power` のJ4は3S表記、逆接保護なし |
| 降圧・USB LDO | LMR51420YDDCR、AMS1117-3.3＋100 µF電解 | LMR51420YDDCR、AMS1117-3.3（電解なし） |
| CANトランシーバ | TCAN3413DR、STB=GPIO7、J101・J102の2個 | SN65HVD230、RsはGND |
| 電流計測 | INA226×3（0x41・0x45・0x4F、すべて10 mΩ） | INA226×3、ICS向け5 V LDOが残る |
| ジョイスティック・トリム | Inputsシート（外付けADC ADS7038をSPIで接続、RTN監視、自己診断分圧、トリム） | シートなし |
| 診断記録 | Storageシート（microSD、SDMMC 1ビット、電流制限付き電源スイッチ） | なし |

回路図を作成したら、対象コミットを記して本節を更新する。

**照合先**  
[設計仕様](cockpit_control_board_spec.md) ／ [旧作業シートの親回路図](https://github.com/wasa-birdman-43rd/Hard/blob/32679ef7a74073fea1e1d20c7c4dff83a5a65707/Cockpit/Cockpit.kicad_sch) ／ [Tail回路図 `59cfcb4`](https://github.com/wasa-birdman-43rd/Hard/tree/59cfcb4f35caf52019e802b4fc9dfea30e7f48dc/Tail)

## 次回の照合

KiCadの更新後は、対象コミットを明記し、確認できた配線・部品・ピン番号を更新する。採用方針を変更したときは各仕様書と[設計判断の記録](../decisions/electrical_design_decisions.md)を更新する。ERCや実機で確認した項目は、使用した回路図の版と合わせて[試験資料](../tests/README.md)に記録する。
