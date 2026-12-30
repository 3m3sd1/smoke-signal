"""Smallest hip shift, lean and twist that lets the v6 arms reach the tools on the desk, feet planted. Sums only; prints poses.

python working_pose.py
Angles in degrees about the pelvis: yaw + turns his right shoulder forward, pitch + leans forward, roll + leans to his right (the ink pot).
"""
import numpy as np
from scipy.optimize import minimize
from scipy.spatial.transform import Rotation as R

HIP = np.array((0, 0, 1.42))
SHOULDER = {'R': np.array((-.711, 0, 2.312)), 'L': np.array((.711, 0, 2.312))}
LEGS = [(np.array((s * .46, 0, 1.42)), np.array((s * .62, 0, .54))) for s in (1, -1)]
LEG = .893                      # hip to ankle, straight
REACH = 1.24 - .03              # shoulder to palm: arm, glove and shoulder shrug, less a little slack


def turn(yaw, pitch, roll):
    return R.from_euler('ZXY', (yaw, pitch, -roll), degrees=True)


def place(p, x):
    return turn(*x[3:]).apply(p - HIP) + HIP + x[:3]


def solve(targets, twist=1., free=(1, 1, 1)):
    def cost(x):
        return ((x[:2] / .1) ** 2).sum() + (x[2] / .08) ** 2 + (x[3] / (10 * twist)) ** 2 + (x[4] / 9) ** 2 + (x[5] / 8) ** 2
    cons = [dict(type='ineq', fun=lambda x, s=s, t=t: REACH - np.linalg.norm(place(SHOULDER[s], x) - t)) for s, t in targets]
    cons += [dict(type='ineq', fun=lambda x, a=a, b=b: LEG - np.linalg.norm(place(a, x) - b)) for a, b in LEGS]
    best = None
    for guess in ((-.1, -.1, -.1, 20, 10, 10), (0, 0, 0, 0, 20, 0), (-.2, 0, -.1, 0, 0, 25), (0, 0, -.05, -30, 10, 0)):
        r = minimize(cost, guess, constraints=cons, method='SLSQP', options=dict(maxiter=400))
        if r.success and (best is None or r.fun < best.fun):
            best = r
    return best


if __name__ == '__main__':
    AXIS = np.array((-.125, .045, 1.)); AXIS /= np.linalg.norm(AXIS)
    NIB = np.array((-2.012, -1.34, .8923))
    TILT = None
    for grip in (.85, .99, 1.15):
        for hold in (.10, .15):
            contact = NIB + AXIS * grip
            to = SHOULDER['R'] + (-.3, -.3, 0) - contact
            palm = contact + hold * to / np.linalg.norm(to)
            r = solve([('R', palm)])
            print('BRUSH grip', grip, 'hold', hold, 'cost', round(r.fun, 1), 'shift', r.x[:3].round(3), 'yaw pitch roll', r.x[3:].round(1))
    for name, palm in (('SCROLL right end', np.array((.74, -1.42, 1.50))),):
        r = solve([('L', palm)])
        print(name, 'cost', round(r.fun, 1), 'shift', r.x[:3].round(3), 'yaw pitch roll', r.x[3:].round(1))
