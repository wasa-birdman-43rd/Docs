"""力が落ちたときに、失速までの時間と、区域を避けるのに要る距離を概算する。

パイロットに何を見せるか（decisions/records/2027-01-01_pilot-information.md）を考えるための計算で、飛行に使わない。
質量1点の前後と上下の動きだけを入れた。機体の縦の安定、たわみ、プロペラの効率、横滑りは入れていない。
前提の値はすべて仮で、43代の機体の値ではない。使い方：python3 speed_margin.py
"""

import math

MASS, AREA, SPAN = 99, 30, 30  # 質量 [kg]、翼面積 [m2]、翼幅 [m]
CD0, CL_MAX, OSWALD = 0.018, 1.4, 0.9
RHO, G = 1.18, 9.81
SPEED, HEIGHT, WING = 7.0, 3.0, 1.5  # 飛ぶ速さ [m/s]、高度 [m]、翼が高度の基準より上にある長さ [m]
WEIGHT = MASS * G


def drag(v, lift, h):
    """水面効果を入れた抵抗 [N]。"""
    q = 0.5 * RHO * v * v * AREA
    ground = (16 * (h + WING) / SPAN) ** 2
    ground /= 1 + ground
    cl = lift / q
    return q * (CD0 + ground * cl * cl / (math.pi * OSWALD * SPAN**2 / AREA))


def hold(power):
    """エレベーターで高度を保ち続けたとき。0.3 m/s遅くなるまでと、失速までの時間 [s]。"""
    v, t, slow, dt = SPEED, 0.0, None, 0.01
    while v > STALL:
        v += (power * NEED / v - drag(v, WEIGHT, HEIGHT)) / MASS * dt
        t += dt
        if slow is None and v < SPEED - 0.3:
            slow = t
        if t > 120:
            return slow, None
    return slow, t


def leave(power):
    """舵を動かさず、迎角が変わらないとしたとき。一番遅い速さ [m/s] と、水面に着くまでの時間 [s]。"""
    v, path, h, t, low, dt = SPEED, 0.0, HEIGHT, 0.0, SPEED, 0.005
    cl = 2 * WEIGHT / (RHO * SPEED**2 * AREA)
    while h > 0 and t < 300:
        lift = 0.5 * RHO * v * v * AREA * cl
        v += ((power * NEED / v - drag(v, lift, h)) / MASS - G * math.sin(path)) * dt
        path += (lift - WEIGHT * math.cos(path)) / (MASS * v) * dt
        h += v * math.sin(path) * dt
        t += dt
        low = min(low, v)
    return low, t


def avoid(bank, tail=2.0, react=10.0):
    """区域の縁へ正面から向かい、縁と平行になるまでに進む時間 [s]。tailは追い風 [m/s]、reactは傾け始めるまで [s]。"""
    heading, x, t, roll, dt = 0.0, 0.0, 0.0, 0.0, 0.02
    while heading < math.pi / 2:
        t += dt
        if t > react:
            roll = min(bank, roll + 3 * dt)  # 傾く速さは毎秒3度とみなす
        heading += G * math.tan(math.radians(roll)) / SPEED * dt
        x += (SPEED * math.cos(heading) + tail) * dt
    return x / (SPEED + tail)


STALL = math.sqrt(2 * WEIGHT / (RHO * AREA * CL_MAX))
NEED = drag(SPEED, WEIGHT, HEIGHT) * SPEED

if __name__ == "__main__":
    print(f"失速する速さ {STALL:.2f} m/s、余裕 {SPEED - STALL:.2f} m/s、要る力 {NEED:.0f} W")
    for p in (0.9, 0.8, 0.5, 0.0):
        slow, stall = hold(p)
        low, down = leave(p)
        print(f"力{p:4.0%}  高度を保つ：−0.3 m/sまで {slow:.1f} s、失速まで {f'{stall:.1f} s' if stall else 'しない'}"
              f"　舵そのまま：一番遅い速さ {low:.2f} m/s、着水まで {f'{down:.0f} s' if down < 299 else '300 s以上'}")
    for b in (1.5, 3.0):
        print(f"傾き{b}度で避ける：約{avoid(b):.0f} s前に気付く必要がある（追い風2 m/s、反応10 s）")
