# Design a 3D-printed wind turbine blade

**A high school competition guide by Arman Arghavani · University of Waterloo Mechanical Engineering**

Two rotors spin in the same wind. One screams past 1,000 RPM. The other turns at 650 RPM and lights a brighter bulb. Which wins?

Check the scoring sheet. If the judges measure electrical power, the slower rotor can win. A generator resists turning when it delivers current. Your job is to build blades that can keep turning **under that load**.

**[Get Blade Lab](blade-lab.html)** · Open the file on GitHub, click **Download raw file**, then open the saved HTML in a browser. It works offline. You can complete the first design with this calculator, a CAD program and a slicer. QBlade is optional.

> **Try this first.** Leave the example settings in place. Move the section slider from root to tip. Watch the blade flatten. Then change the tip speed ratio from 4 to 5. The target speed rises and the blade gets flatter again. By the end of this guide you'll know why, and how to decide which version to print.

[Plan](#1-start-with-the-test-rig) · [Shape](#2-read-a-blade-from-root-to-tip) · [Calculate](#3-build-your-first-design) · [Print](#4-turn-the-shape-into-a-part) · [Test](#5-find-the-better-blade) · [Simulate](#6-go-further-with-qblade)

## 1. Start with the test rig

Write down the scoring formula, maximum **assembled** diameter, blade count rules, shaft and hub dimensions, generator, permitted load, wind settings, start procedure and time limit. Ask for the rig's speed limit and shutdown procedure. If your rules differ from this example, use your rules.

| Blade Lab input | First prototype | How to choose yours |
|---|---:|---|
| Tunnel width × height | 914.4 × 914.4 mm | Measure the test section at the rotor. This example uses a 3 ft square tunnel. |
| Wind speed | 5 m/s | Use the organizer's reference speed. If allowed, map the empty test section at the center and around the disk. |
| Rotor radius R | 275 mm | Shaft center to nominal tip. Leave room for corners, mounting error and flex. |
| Hub radius H | 25 mm | Shaft center to where the airfoil begins. The exposed span is R − H = 250 mm. |
| Blades | 3 | Start with three identical blades spaced 120° apart. |
| Tip speed ratio λ | 4 | A first trial for this rotor. If you know the generator's useful loaded RPM, work backward below. |
| Root → tip chord | 60 → 20 mm | A straight taper that is easy to change and measure. |
| Target attack / pitch offset | 5° / 0° | Trial settings. Use the same offset on every blade. |

**Check fit twice.** A centered 550 mm disk leaves 182.2 mm per side. The example's square-cut tip corners sweep about **550.8 mm** in diameter. If 550 mm is a hard limit, reduce R and measure the assembled sweep. The calculator checks the aerodynamic mesh only.

**Check the tunnel separately.** The nominal disk area is πR² = 0.2376 m². Divide by the tunnel area (0.9144² m²) to get **28.4% blockage**. Walls can accelerate air around the rotor and bias the result. This is substantial. Ask the operator about permitted size and corrections. Record the ratio and compare designs in the same setup. A width rule alone cannot guarantee clean flow.

## 2. Read a blade from root to tip

![Three sections at equal scale. Pitch decreases from 56.4 degrees at the root to 4.5 at the tip.](twist.svg)

A horizontal-axis turbine faces its shaft into the wind. The blades sweep a circle called the **rotor disk**. Imagine slicing one blade across its length like a loaf of bread. Each slice is a **station**, and its curved outline is an **airfoil**.

- The **root** attaches to the hub. The **tip** travels farthest each revolution.
- The **chord** is the straight line from the rounded leading edge to the thin trailing edge. A shorter chord toward the tip gives **taper**.
- **Pitch** is the chord's angle to the rotor disk. The change in pitch along a blade is **twist**.
- **Relative wind** is the air motion a moving slice feels. Lift acts perpendicular to it and drag acts along it. Part of lift pulls the blade around the shaft. Drag opposes that motion. The turning effect is **torque**. The same turning force farther from the shaft produces more torque.

Imagine holding your hand out while cycling into a crosswind. Ride faster and the breeze seems to come more from ahead. The blade tip is the faster cyclist. It needs less pitch than the root to meet the air at the same **angle of attack**, the angle between chord and relative wind.

In Blade Lab's section view, the orange line shows relative flow and the dashed line shows chord. The angle between them is attack. Too much attack can make the flow detach, increasing drag and often reducing lift. That's **stall**.

## 3. Build your first design

### Match the speed to the generator

Tip speed ratio tells you how fast the tip moves compared with the wind. At λ = 4 in 5 m/s wind, the tip travels at 20 m/s. Use **metres** in these equations and RPM at the rotor shaft.

```text
Target RPM = 60 × λ × wind speed / (2πR) = 694
         λ = 2πR × measured RPM / (60 × wind speed)
```

If a direct-drive generator works well near 600 RPM under load, try λ ≈ 3.46 for this example. With gears, convert generator speed to rotor speed first. The rotor settles where driving torque balances generator resistance and losses. Setting λ in the calculator designs a shape for that speed. It cannot make the rotor reach it.

### Follow one slice through the math

Blade Lab uses 41 equally spaced stations. It scales a **NACA 4408** section at each one. The first 4 means the centerline bows by 4% of chord, the second 4 puts that maximum at 40% back from the nose, and 08 gives about 8% maximum thickness. At the 20 mm tip that's only **1.6 mm** at the thickest point.

Try station 27, counting the root as zero. It's 67.5% along the exposed blade and 70.5% of the way out from the shaft. Those percentages use different starting points.

| Quantity | Calculation | Example |
|---|---|---:|
| Radius r | H + 0.675 × span | 193.75 mm |
| Chord c | 60 + 0.675 × (20 − 60) | 33 mm |
| Local speed U | λ × wind speed × r/R | 14.09 m/s |
| Axial speed at disk Vₐ | ⅔ × wind speed | 3.33 m/s |
| Relative speed W | √(U² + Vₐ²) | 14.48 m/s |
| Inflow angle φ | arctan(Vₐ/U), in degrees | 13.31° |
| Section pitch β | φ − target attack + offset | 8.31° |
| Reynolds number Re | density × W × c in metres / dynamic viscosity | 32,519 |

**Why two thirds?** An extracting rotor slows the air. We borrow the ideal maximum-power disk assumption of one-third axial slowdown and ignore wake rotation. Using the full incoming speed instead gives about 14.95 m/s at this station. Both are estimates. Real slowdown varies with radius and load, especially near the hub and tip.

The calculator uses air density 1.225 kg/m³ and dynamic viscosity 0.000018 Pa·s. Reynolds number describes the balance between inertia and viscosity. It helps you find airfoil tests relevant to your scale. Here Re runs from roughly **15,500 to 32,600**. A full-size aircraft wing can behave very differently.

**What changes what?** Changing chord changes thickness and Re. Changing blade count changes spacing and total blade area. Neither recalculates the assumed slowdown. At fixed λ, doubling wind speed doubles target RPM and Re while leaving the designed twist unchanged. Adding 2° offset increases pitch everywhere and reduces modeled attack from 5° to 3°. Real RPM can change too.

This is a starting geometry with a chosen taper. It does not solve blade loads, optimize chord, predict startup or certify strength.

### Put a ceiling on expectations

Wind power crossing the nominal disk is ½ × density × πR² × wind speed³ = **18.2 W**. In uniform, unconfined flow the ideal Betz limit is 16/27 of that, about **10.8 W** of shaft power. Real blades, bearings and the generator cost more. A confined tunnel can distort this comparison. Use measured output for scoring.

## 4. Turn the shape into a part

1. **Save your settings and download both files.** The CSV lists the stations. The STL contains one closed airfoil loft in millimetres. STL files do not store units. Import as mm and verify the 250 mm example span. The original repository STL uses a different scale and geometry.
2. **Orient the blade.** In the export, +Z runs from shaft toward tip, +Y points downstream and the blade travels toward −X at this position. The quarter-chord line is the stacking axis. The rounded nose leads. At positive pitch the nose sits upstream of the tail. Rotate copies around Y by 360° divided by blade count. Mirroring just one blade reverses its handedness.
3. **Build the attachment in CAD.** In Onshape or another CAD tool, model the actual shaft, hub and fasteners. If mesh editing is awkward, loft matching 4408 profiles through the CSV stations, rotating each around its quarter chord. Add a sturdy root with a smooth fillet into the blade. Reserve room for fasteners and a way to set equal pitch. Recheck the sweep and rear clearance. The steep modeled inner sections may need to give way to the mount.
4. **Print a short tip sample first.** The mathematical profile closes to a sharp edge. Inspect the slicer's layer preview. If the tail vanishes, truncate or thicken it consistently and recheck the chord. Check the nose for flat spots. Print a root fit sample before committing to a set.
5. **Make a matched set.** Keep orientation and settings consistent. Weigh the blades and compare their balance points. With power disconnected, check the assembled rotor on a low-friction shaft. If one side repeatedly settles down, correct the imbalance. Verify pitch with a shared jig and check that all tips track the same plane.

**Material and finish.** The same geometry equations work across filaments. Material, layer direction and print quality affect stiffness, fatigue, heat resistance and mass. Flex can change pitch under load. Layer ridges, seams and bumps near the nose can change where airflow becomes turbulent or separates, especially at low Re. Remove blobs carefully and preserve the nose shape. Test smoothing on a matched set and rebalance after finishing. A smoother surface is no guarantee of more power.

> **Before spinning** have the supervisor check the attachment, print integrity, guard, speed limits and emergency stop. Keep people out of the rotor plane. Start at low wind behind containment. Stop for vibration, rubbing, cracks or loose hardware. Isolate the rig and wait for a complete stop before adjustments. Static balance alone cannot establish safety.

## 5. Find the better blade

Start with the competition's actual load. For steady DC, measure voltage **across** the load and current **through** it. Never put a meter in current mode directly across the generator. With a known resistor, use P = V²/R_load. For fluctuating output, average simultaneous voltage × current samples. Use the organizer's power meter for AC. For an energy score, sum power × elapsed time in seconds to get joules.

| Run | Wind | Offset | Load | Starts unaided? | RPM | Volts | Amps | Watts |
|---|---:|---:|---:|---|---:|---:|---:|---:|
| Illustrative only | 5 m/s | 0° | 10 Ω | Yes | 650 | 4.0 | 0.40 | 1.60 |

That example gives λ = 3.74 and converts 1.60/18.2 ≈ 8.8% of reference wind power to electricity. Shaft power requires torque in N·m × 2π × RPM/60. Dividing shaft power by wind power gives the rotor power coefficient, Cₚ.

**First experiment:** try offsets of 0°, +2° and −2° with the same blades if the hub permits. Keep wind, location, load and measurement time fixed. Repeat each at least three times from rest in mixed order. Record failed starts according to the rules. Compare mean score and range. If the difference is smaller than the run-to-run scatter, repeat before declaring a winner.

| What you observe | What to try next |
|---|---|
| Needs a push | Check rubbing, bearing friction and generator resistance. Try more pitch to reduce extreme startup attack. Retest from rest. |
| Spins fast but scores poorly | Check wiring and current under load. Open-circuit voltage can be high while delivered power is zero. |
| Loaded RPM stays well below target | Calculate actual λ. Try designing for that lower ratio. Compare against the original under the same load. |
| Little improvement from pitch | Keep the best offset and change one chord dimension by 10%. Check thickness, balance and startup again. |

## 6. Go further with QBlade

Use simulation to decide which **two** prototypes are worth printing. Module names vary with release.

1. **Airfoil.** Generate NACA 4408. Inspect the nose and trailing edge. Blade Lab uses the four-digit thickness equation with the final coefficient changed from −0.1015 to −0.1036 to close the tail. Match the section you plan to build. A closed 2D outline alone doesn't guarantee a printable solid.
2. **Airfoil analysis.** A polar is a table of lift and drag coefficients (Cl and Cd) versus attack at a given Re. Bracket your CSV values, for example 15k, 20k, 25k, 30k and 35k. Sweep −4° to 12° in 0.25° steps to start. Check convergence, panel sensitivity and transition assumptions. Missing points are unknown. At these low Re, even converged predictions can be unreliable.
3. **Choose attack.** Look for a broad region of positive lift and high Cl/Cd below stall across several polars. Compare with measured data where available. If 5° sits on a narrow spike, try a nearby stable value and regenerate the geometry.
4. **360° extrapolation.** Extend each trusted polar using Montgomerie or Viterna. Overlay the original, check both joins and examine sensitivity to high-angle drag. Extrapolation estimates missing angles. Rotational stall delay is a separate effect. Startup needs a physical test.
5. **Horizontal-axis blade design.** Enter blade count, hub radius and stations in the units shown. Convert mm to m when needed. Check whether positions start at the hub or shaft. Confirm the final radius is 0.275 m, match twist signs and pitch axis, assign the corresponding polar sets and inspect the rotor. Avoid applying the offset twice.
6. **Blade element momentum (BEM).** This method divides the rotor into rings and matches blade forces to changes in airflow. Sweep λ from 2 to 7 at 5 m/s, checking convergence and hub/tip losses. Plot Cₚ against λ and torque against RPM. Compare torque with the generator's resisting torque at the same shaft speed. A peak the loaded rotor never reaches won't help the score. Compare a chord/twist optimization against the baseline using identical settings.

**Optional CFD.** To investigate a tunnel discrepancy, compare a rotating rotor model in the actual tunnel with a much wider domain at the same reference wind and RPM. Match wall conditions, refine the mesh near blades and wake, check torque sensitivity to mesh and time step, and report the transition model. Compare averaged shaft torque with measurements. An airflow picture alone can't validate power.

## Sources and original work

- [U.S. Department of Energy · Small Wind Guidebook](https://windexchange.energy.gov/small-wind-guidebook) — swept area, wind power and Betz limit.
- [NASA Glenn · Reynolds number](https://www.grc.nasa.gov/www/k-12/airplane/reynolds.html) and [University of Illinois · Low-Speed Airfoil Tests](https://m-selig.ae.illinois.edu/uiuc_lsat.html) — scaling and experimental airfoil data. These do not establish 4408 as the best profile here.
- [PDAS · NACA camber line](https://www.pdas.com/naca456mean2.html) and [thickness distribution](https://www.pdas.com/naca456thick4.html) — geometry behind the export.
- [Blockage corrections in wind tunnel tests of small horizontal-axis wind turbines](https://doi.org/10.1016/j.expthermflusci.2010.12.005) — further reading on wall interference.
- [QBlade](https://qblade.org/) · [Version-specific documentation](https://docs.qblade.org/).

The original [rough draft](How%20to%20Design%20and%20Optimize%20Turbine%20Blades%20Rough%20Draft-%20Arman%20Arghavani.pdf) and [earlier STL](NACA_4408_Blades_0deg.stl) are preserved for context. Use the guide above for the revised calculations. The earlier STL spans 0.025 to 0.275 along Z in file units. Import as metres to reproduce a 250 mm span.
