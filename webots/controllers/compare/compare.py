"""Three-sensor steering. Supervisor position is used only for scoring and stopping."""
from controller import Supervisor
import sys
import math

mode = sys.argv[1] if len(sys.argv)>1 else 'baseline'
assert mode in ('baseline','pid')
KP, KI, KD = 2.6, 0.28, 0.065
def clamp(x, limit):
    return max(-limit, min(limit, x))

class Steering:
    def reset(self):
        self.integral = self.filtered = 0.0

    def speeds(self, code, seconds):
        # Signed centroid in sensor spacings. Positive means line to left.
        error = (int(code[0])-int(code[2])) / code.count('1')
        self.integral = clamp(self.integral + error*seconds, 1.0)
        # Low-pass derivative limits spikes when a sensor switches.
        rate = (error-self.filtered)/(0.08+seconds)
        self.filtered += rate*seconds
        correction = clamp(KP*error + KI*self.integral + KD*rate, 2.4)
        # Same mean wheel command per pattern as the baseline.
        base = sum(SPEEDS[code])/2
        return base-correction, base+correction

pid = Steering()
pid.reset()
errors = []


THRESHOLD = 626.3  # From the three measured calibration midpoints
# Left, centre, right. 1 = black. Values are left and right motor speeds (rad/s).
SPEEDS = {
    '010': (2.6, 2.6),
    '110': (0.8, 3.4),
    '100': (-0.6, 3.4),
    '011': (3.4, 0.8),
    '001': (3.4, -0.6),
    '111': (1.0, 1.0),
    '101': (1.0, 1.0),
}

bot = Supervisor()
body = bot.getSelf()
dt = int(bot.getBasicTimeStep())
sensors = [bot.getDevice('ir ' + s) for s in ('left', 'centre', 'right')]
motors = [bot.getDevice(s + ' motor') for s in ('left', 'right')]
for sensor in sensors:
    sensor.enable(dt)
for motor in motors:
    motor.setPosition(float('inf'))
    motor.setVelocity(0)

def drive(left, right):
    motors[0].setVelocity(left)
    motors[1].setVelocity(right)

def step():
    if bot.step(dt) == -1:
        raise SystemExit

for _ in range(round(800 / dt)):
    step()
start = bot.getTime()
gate = losses = 0
missing = 0
next_log = 0
direction = 1
previous_x = body.getPosition()[0]
print(mode.upper(), 'Line test | 1 = black | order L C R | threshold 626.3', flush=True)
while True:
    step()
    elapsed = bot.getTime() - start
    readings = [s.getValue() for s in sensors]
    code = ''.join('1' if v < THRESHOLD else '0' for v in readings)
    if code == '000':
        if missing == 0:
            losses += 1
            pid.reset()
        missing += dt
        if missing >= 1200:
            print('STOP: line lost for 1.2 s', readings, flush=True)
            break
        drive(-1.2 * direction, 1.2 * direction)
    else:
        missing = 0
        if code[0] != code[2]:
            direction = 1 if code[0] == '1' else -1
        command = SPEEDS[code] if mode == 'baseline' else pid.speeds(code, dt/1000)
        drive(*command)

    # Check ordered gates, then a forward crossing of the original start position.
    x, y, _ = body.getPosition()
    # Axle midpoint distance to the ideal stadium centreline, in mm.
    errors.append(1000*abs(math.hypot(max(abs(x)-0.24, 0), y)-0.24))
    if (x > .39, y > .18 and abs(x) < .18, x < -.39,
        previous_x < -.18 <= x and abs(y + .24) < .05)[gate]:
        gate += 1
        print(f'Checkpoint {gate}/4', flush=True)
        if gate == 4:
            print(f'LAP COMPLETE | {elapsed:.2f} s | line losses: {losses}', flush=True)
            break
    previous_x = x
    if elapsed >= next_log:
        print(f'{elapsed:5.1f}s  {code}  IR: {readings[0]:.0f} {readings[1]:.0f} {readings[2]:.0f}', flush=True)
        next_log += 1
    if elapsed >= 65:
        print('STOP: 65 s timeout', flush=True)
        break
drive(0, 0)
if errors:
    rms = math.sqrt(sum(e*e for e in errors)/len(errors))
    print(f'{mode.upper()} | axle RMS error: {rms:.2f} mm | peak: {max(errors):.2f} mm', flush=True)
while bot.step(dt) != -1:
    pass
