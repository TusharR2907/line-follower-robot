# Line-Following Robot · LFR V2

A two-wheel differential-drive robot designed to follow a dark line on a light surface. Three downward-facing infrared sensors sit ahead of the drive wheels so the controller can detect a bend before the axle reaches it.

**Current stage — mechanical CAD.** I assembled V2 in Autodesk Fusion 360 and checked the exported STEP geometry. Webots simulation, Python control and PID tuning are planned. Physical testing and line-following performance remain unverified.

![Isometric view of the LFR V2 chassis, drive wheels, ESP32 and four-cell battery holder](images/01-isometric.png)

## Mechanical layout

I designed the chassis and mounting supports, positioned the components and set up the joints in Fusion. The assembly also uses downloaded component models. Their credits are listed below as pending verification.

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

The original axle target was 55 mm from the front. The final CAD position is 57.478 mm. The nominal wheel selection was 65 mm, while the model measures 68 mm across the tread. The first simulation will use the measured geometry.

## Estimates and design assumptions

| Parameter | Starting value | Basis |
| --- | ---: | --- |
| Drive wheel track | ≈193 mm | Estimated between tyre midplanes |
| Sensor lead ahead of axle | ≈56.7 mm | Estimated from the optical tip positions |
| Sensor clearance target | 3–5 mm | Design target pending sensor calibration |
| Motor speed | 150 RPM | Proposed motor rating, unverified under load |
| Mass, centre of gravity and wheel friction | TBD | Needed for simulation tuning |

## Connector clearance

Fusion flagged overlaps between the four-pin sensor connectors and the support plate. The simulation plan uses simplified collision shapes and excludes connector detail. A physical build would require checking connector clearance and resolving those overlaps.

## Planned simulation and control

1. **Build the Webots model.** Keep the chassis and two drive wheels separate, define collision shapes, add motorised wheel joints and model the rear support.

2. **Validate motion.** Check ground contact, forward travel and turning in both directions before enabling line following.

3. **Calibrate the sensors.** Compare each sensor's readings over the line and background. Track width and detection thresholds are TBD.

4. **Implement a Python baseline.** Use the three readings to steer and define a safe response when the line is lost.

5. **Evaluate PID steering.** Compare the baseline and PID controllers on the same track at the same target speed. Record line losses, tracking error and lap time.

No simulation results are available yet. Webots version, controller entry point, run instructions and PID gains are TBD.

## Third-party CAD model credits

| Model | Creator and source | Licence or redistribution terms |
| --- | --- | --- |
| BO motor and wheel | [Add creators and original model links] | [Verify each model] |
| Ball caster | [Add creator and source] | [Verify] |
| TCRT5000 module | [Add creator and source] | [Verify] |
| ESP32 development board | [Add creator and source] | [Verify] |
| DRV8833 carrier | [Add creator and source] | [Verify] |
| Four-AA holder and cells | [Add creators and original model links] | [Verify each model] |

Redistribution permissions for the downloaded models are unconfirmed. Check the terms for each part before sharing the full assembly.
