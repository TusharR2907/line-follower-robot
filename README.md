# Line-Following Robot · LFR V2

A two-wheel differential-drive robot designed to follow a dark line on a light surface. Three downward-facing infrared sensors sit ahead of the drive wheels so the controller can detect a bend before the axle reaches it.

**Simulated in Webots with Python.** The PID controller completed the oval in 30.46 s with zero line losses. A separate recovery test crossed a 30 mm gap in 340 ms. Sharp corners remain a challenge. Physical testing is pending.

[Run the simulation](#run-the-simulation) · [Review the results](#simulation-results) · [Download results as CSV](results.csv)

![Isometric view of the LFR V2 chassis, drive wheels, ESP32 and four-cell battery holder](images/01-isometric.png)

## Mechanical layout

I designed the chassis and mounting supports, positioned the components and set up the joints in Fusion. The assembly also uses downloaded component models. See [third-party CAD model credits](#third-party-cad-model-credits) for source notes.

| Assembly | CAD configuration | Purpose |
| --- | --- | --- |
| Drive | Two BO geared motors and two wheels with independent revolute joints | Steer by varying left and right wheel speeds |
| Rear support | Ball caster on a spacer, with a ball joint in the housing | Support the rear while allowing turns |
| Front sensing | Three TCRT5000 modules on a common bracket | Sample the track at left, centre and right |
| Electronics | ESP32 development board, DRV8833 dual motor driver and four-AA holder | Reserve mounting space for the proposed hardware |

The electronics are included for mechanical layout. Wiring, power regulation and electrical compatibility still need verification.

## CAD views

### Underside

![Underside showing the two geared motors, three front sensors and rear ball caster](images/02-bottom-view.png)

### Electronics layout

![Top view showing the ESP32, motor driver and battery holder with the sensor end facing up](images/03-electronics.png)

### Ground clearance

![Side view showing the front sensor tip above the ground and the rear caster level with the tyre bottom at this scale](images/04-side-clearance.png)

## What changed from V1 to V2

In V1, the drive axles were at different heights and the sensors were unevenly spaced. I rebuilt the assembly using the chassis as the reference for both motors and a symmetric pattern for the sensor array.

| CAD check | V1 | V2 |
| --- | ---: | ---: |
| Difference in axle heights | 2.264 mm | 0 mm at measured precision |
| Adjacent sensor spacing | Approximately 40 mm and 30 mm | 20 mm and 20 mm |

I also adjusted the caster spacer during **V2**. Increasing its height from 29.597 mm to 29.901 mm reduced the calculated gap beneath the caster from about 0.310 mm to 0.006 mm. That residual gap describes the CAD geometry only.

## Dimensions from the corrected V2 STEP export

The dimensions below come from the CAD geometry in `LFR-v2(1).step`. The front is the sensor end. The ground reference is a plane tangent to the lowest points of both tyres. Values are rounded and do not imply manufacturing tolerances.

| Feature | CAD measurement |
| --- | ---: |
| Chassis, front to rear × left to right × thickness | 152.612 × 160 × 3 mm |
| Tyre outside diameter | 68 mm |
| Axle centre below chassis underside, both sides | 11.400 mm |
| Front edge to axle centreline | 57.478 mm |
| Inner tyre to chassis side, each side | 3 mm |
| Ground to chassis underside | 45.400 mm |
| Sensor support plate | 80 × 15 × 3 mm |
| Lowest sensor tip above tyre ground plane | 4.56 mm |
| Caster ball diameter | 14 mm |
| Caster assembly height | 15.6 mm |

The original axle target was 55 mm from the front. The final CAD position is 57.478 mm. The nominal wheel selection was 65 mm, while the model measures 68 mm across the tread. The simulation uses a 34 mm wheel radius.

## Estimates and design assumptions

| Parameter | Starting value | Basis |
| --- | ---: | --- |
| Drive wheel track | ≈193 mm | Estimated between tyre midplanes |
| Sensor lead ahead of axle | ≈56.7 mm | Estimated from the optical tip positions |
| Sensor clearance target | 3–5 mm | Design target pending physical calibration |
| Motor speed | 150 RPM | Proposed motor rating, unverified under load |
| Mass, centre of gravity and wheel friction | TBD | Physical values unverified |

## Connector clearance

Fusion flagged overlaps between the four-pin sensor connectors and the support plate. The simulation uses simplified collision shapes and excludes connector detail. A physical build would require checking connector clearance and resolving those overlaps.

## Run the simulation

1. Download the repository ZIP and extract it. Keep `webots/controllers` and `webots/worlds` together.
2. Use Webots R2027a with Python 3 configured. Choose **File → Open World**, open [pid.wbt](webots/worlds/pid.wbt) on your computer and press Play.
3. Read the final two console lines. Reload the original world between trials without saving a moved robot. Open the other worlds below to change tests. No manual gain edits are needed.

The public worlds use simple visual shapes because the downloaded CAD components have unverified redistribution terms. The recorded tests used CAD visuals. The public versions retain the sensor positions, wheel joints, collision shapes and simulated masses (400 g body, 45 g per wheel, 10 g caster ball). These masses are assumptions. The public versions have not been rerun in Webots.

## Simulation results

| World | Outcome | Time (s) | Axle RMS (mm) | Peak (mm) | Losses |
| --- | --- | ---: | ---: | ---: | ---: |
| [Oval baseline](webots/worlds/baseline.wbt) | 4/4 | 31.80 | 2.58 | 5.00 | 0 |
| [Oval PID](webots/worlds/pid.wbt) | 4/4 | 30.46 | 2.58 | 5.68 | 0 |
| [Sharp turns](webots/worlds/01_sharp_turns.wbt) | 4/4 | 42.68 | 4.68 | 15.98 | 125 |
| Sharp turns, second start | Lost at 1/4 | 18.19 | 4.51 | 11.68 | 12 |
| [S-curve](webots/worlds/02_s_curve.wbt) | 4/4 | 40.39 | 2.49 | 4.95 | 0 |
| [Variable width](webots/worlds/03_variable_width.wbt) | 4/4 | 51.77 | 2.70 | 5.00 | 22 |
| [Broken line, pivot](webots/worlds/04_broken_line.wbt) | Lost at 0/4 | 3.89 | 0.01 | 0.02 | 1 |
| [Broken line, forward recovery](webots/worlds/04_gap_v3.wbt) | 4/4 | 38.97 | 2.65 | 5.00 | 1 |

These are individual runs. Failed runs show elapsed time and errors up to the stop. Track lengths differ. On the oval, PID cut lap time by 1.34 s (4.21%) at the same reported RMS error, while peak error increased by 0.68 mm.

The sharp-turn runs started with 0.00 and 2.93 mm of axle deviation. The second stopped at the second corner. The difference in starting conditions limits conclusions about repeatability. The S-curve run started 3.69 mm off centre. The bundled worlds start centred.

### How steering works

The three simulated IR sensors averaged about 810 on white and 443 on black during calibration. A reading below 626.3 counts as black. For example, `110` means the left and centre sensors see black.

The [oval controller](webots/controllers/compare/compare.py) compares a wheel-speed table with PID. For a visible line, steering error is (left − right) / (left + centre + right). The gains are Kp = 2.6, Ki = 0.28 and Kd = 0.065. Positive correction slows the left wheel and speeds up the right. Supervisor position is used only for scoring and stopping.

The [track controller](webots/controllers/track_test/track_test.py) counts each transition to `000` as a loss, including brief flickers. It normally pivots to search and stops after 1.2 s without detection. On the 15 mm bend the line can fit between sensors spaced 20 mm apart. On the 45 mm bend all three can see black at once.

For the gap experiment, the V3 world selects a separate recovery mode. It drives straight for up to 500 ms before pivoting. At 2.6 rad/s and a wheel radius of 34 mm, crossing 30 mm takes about 340 ms, matching the recorded recovery. This mode has only been demonstrated on the broken line.

[Track scoring](webots/controllers/track_test/scoring.py) measures the axle midpoint against the reference path, including the missing section. RMS summarises deviation across simulation steps and peak is the largest deviation.

## Third-party CAD model credits

I designed the chassis and supports and assembled the robot in Fusion 360. I used Google Search to find third-party component models. The search links below help locate the original listings. Exact creators, download pages and redistribution terms remain unverified unless specified.

| Component | Fusion name or identifying detail | Source or lookup |
| --- | --- | --- |
| BO gearmotor | bo motor tangential | [Google Search](https://www.google.com/search?q=bo%20motor%20tangential%20CAD%20model) |
| Drive wheel | 65 mm nominal, 68 mm measured | [Google Search](https://www.google.com/search?q=65mm%2068mm%20robot%20wheel%20GrabCAD) |
| Ball caster | Caster Ball Wheel | [Google Search](https://www.google.com/search?q=Caster%20Ball%20Wheel%20CAD%20model) |
| IR module | TCRT5000 | [Google Search](https://www.google.com/search?q=TCRT5000%20CAD%20model) |
| ESP32 board | esp32 type b | [Google Search](https://www.google.com/search?q=esp32%20type%20b%20GrabCAD) |
| Motor driver | DRV8833 dual motor driver carrier | [Pololu STEP model](https://www.pololu.com/product/2130/resources) (manufacturer reference, exact file match pending) |
| Four-AA holder | 1_5V_holder4AA | [Google Search](https://www.google.com/search?q=1_5V_holder4AA%20GrabCAD) |
| Rechargeable cell | Batteria ricaricabile stilo | [Google Search](https://www.google.com/search?q=Batteria%20ricaricabile%20stilo%20CAD%20model) |

The public Webots worlds use simple shapes. The downloaded CAD files are excluded until their redistribution terms can be verified.
