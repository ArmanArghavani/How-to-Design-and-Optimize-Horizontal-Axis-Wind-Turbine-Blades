# Design a 3D-printed wind turbine blade

**A high school competition guide by Arman Arghavani · University of Waterloo Mechanical Engineering**

Two rotors spin in the same wind. One screams past 1,000 RPM. The other turns at 650 RPM and lights a brighter bulb. Which wins?

Check the scoring sheet. If the judges measure electrical power, the slower rotor can win. A generator resists turning when it delivers current. Your job is to build blades that can keep turning **under that load**.

**[Get Blade Lab](../blade-lab.html)** · Open the file on GitHub, click **Download raw file**, then open the saved HTML in a browser. It works offline. You can complete the first design with this calculator, a CAD program and a slicer. QBlade is optional.

> **Try this first.** Uncheck **Optimize blades** to isolate each change. Move the section slider from root to tip. Watch the blade flatten. Then open **Rotor & airfoil** and change the design speed ratio from 4 to 5. The target speed rises and the blade gets flatter again. By the end of this guide you'll know why, and how to decide which version to print.

[Plan](#1-start-with-the-test-rig) · [Shape](#2-read-a-blade-from-root-to-tip) · [Calculate](#3-build-your-first-design) · [Print](#4-turn-the-shape-into-a-part) · [Test](#5-find-the-better-blade) · [Simulate](#6-go-further-with-qblade)

## From airflow to a first prototype

Measure the box **width and height across the wind**. Use the empty test plane where the rotor will sit. Enter the steady core speed, then choose closed tunnel or open air. If you know volume flow Q, enter CFM (cubic feet per minute) or m³/s. Otherwise leave **Estimate** selected. A fan rating at zero back pressure is usually a poor substitute for measured tunnel flow.

**Before optimization**, a 3 m × 3 m closed tunnel at 5 m/s allows the full 550 mm sweep. The blade is 248.43 mm long including the mount, with 228.43 mm of active airfoil and a design speed of 698 RPM. The disk occupies about 2.6% of the tunnel area, below the adjustable 10% cap.

| Starting blade per stage count | Loaded generator RPM | Estimated load power |
|---|---:|---:|
| Direct | 1,335 | 0.495 W |
| One stage, 80 teeth driving 20 | 3,805 | 4.021 W |
| Two stages, 36 → 20 and 74 → 20 | 4,002 | 4.448 W |
| Three stages | 3,838 | 4.092 W |

The **Predicted electrical power** panel shows estimated steady-state watts delivered to the external resistor after the rotor settles. Startup and gusts are excluded. For instantaneous power measure voltage and current together and multiply them. At a constant 4.448 W for 60 seconds, the load receives about 266.9 joules. Expand **How power is calculated** to see the voltages, current and losses for your settings.

A speed increaser trades torque for speed. More gearing also makes the electrical load harder for the rotor to turn. **Replace the example motor and load** before buying gears. The winning ratio depends on both. These are model calculations, not test results.

### Choose what to optimize

Engineering mode starts with **Optimize blades** checked. Changing a design or test input cancels the previous search and recalculates the results. During the search the preview shows the starting design and downloads are paused. When the comparison finishes, the selected blade drives the station table, charts, 3D gearbox and downloads. Uncheck optimization to inspect your starting design. Basic mode and Manual chord disable the blade search.

| Blade goal | How it selects a blade | When to use it |
|---|---|---|
| **Peak efficiency** (default) | Highest supported aerodynamic power coefficient Cₚ, then best tested gearbox with the specified generator and resistance | Design the rotor first and see whether the drivetrain can use its peak |
| **Load power** | Highest estimated electrical watts after matching the drivetrain for each candidate | Compete with a fixed generator and resistor |

**Read the two markers.** The blue ring shows the highest supported fraction of incoming wind power captured by the selected rotor. Gold shows where it settles under load. Compare shaft watts at these two points before accounting for generator losses. The gap shows the effect of operating away from peak efficiency. With the default 3 m tunnel at 5 m/s, the peak-efficiency search selects NACA 2408 at a design TSR of 4.625. Its peak is near TSR 4.42. The loaded rotor runs near TSR 4.42 with 41 driving 20 teeth followed by 53 driving 20, giving about 4.86 W into 10 Ω.

**If the points separate**, check the generator and load. The current ceiling is the smaller of the current rating and (RPM limit / Kv) / (winding + load resistance). Multiply its square by load resistance for the electrical ceiling. With the example ratings, this is about 6.94 W. At 8 m/s even a well-designed rotor may supply far more power than the generator can take. Do not raise equipment limits to move a point on the chart.

**If competition rules allow a different resistance**, the calculator also checks which tested gear train and resistor would support peak TSR. For each ratio use the peak rotor RPM to find the generated voltage E. With j stages and efficiency η per stage, I = peak shaft watts × ηʲ / E, and the required load resistance is E/I − winding resistance. Require the highest stable torque crossing at the peak, a positive resistance in the input range and acceptable current and generator RPM. Display the feasible match with the most load watts. Applying a suggested load runs a new search, which can select a different gearbox or blade. Check thermal and overspeed margins separately.

### Inspect the gearbox

Drag the **3D gearbox** to orbit. Use **Separate stages** to inspect compound shafts. Turn **Input angle** to see the direction and relative speed of each wheel. The two wheels on an intermediate shaft rotate together. Each external mesh reverses the direction. Direct drive shows a coupling.

For the default example, multiply (41/20) × (53/20) to get 5.4325 generator turns per rotor turn. Centers are 30.5 and 36.5 mm apart for the illustrative 1 mm module. The view uses parallel shafts, 20° involute flanks, simplified roots and a 6 mm face width. It is a layout aid. The STEP and STL buttons export the blade only. Design the housing, clearances, shaft support, backlash and tooth strength before fabricating gears.

**How the search works**

1. Screen four NACA profiles (2408, 4408, 4412, 6409), each at the starting speed ratio and attack plus five preset pairs. For each profile use its own geometry and polar table.
2. Refine the leading design twice with successively smaller steps. Vary speed ratio, design attack, two chord multipliers and added tip twist. The chord multipliers vary linearly from root to tip before the smooth caps. Twist adjustment increases linearly from zero at the root. The user pitch offset, boss, rotor envelope and generator limits stay fixed.
3. Rank these trials using BEM with 12 rings and two angles per quadrant, 41 geometry stations and, for Load power, a coarser gear search. Retest the top four alternatives and the highest-ranked alternative for each profile, removing duplicates. Use the full adaptive geometry, 32 rings, six angles per quadrant for finalists and the baseline. In Peak efficiency mode refine the best supported TSR sample locally at 0.05 and 0.01 spacing, then match the selected blade to the drivetrain. In Load power mode test the full gear range for each finalist.
4. Reject alternatives that fail geometry checks, miss the sampling tolerance or fall below the minimum nominal airfoil thickness (default 1 mm). At the point used for scoring reject failed convergence, bounded induction, polar extensions and power coefficients above 16/27. Keep the starting design unless a qualifying alternative improves the selected score. The starting design remains a reference even if it triggers warnings.

This is a finite search. A coarse ranking can miss a better design. Nominal section thickness is the thickest part of each profile, so a sharp tail still needs work. Confirm performance, strength and starting torque with the actual competition rig.

### Engineering mode (default)

**Try a pitch experiment.** Turn off optimization. Under Rotor & airfoil, move pitch offset from 0° to +3°. The section shapes rotate, changing lift and drag. Look for the gold point on the power curve. The generator may now reach its best speed with different gears. Return to 0° before comparing with the default example.

The calculator works offline. It uses the chosen taper, twist and pitch to predict steady torque. The CAD station table shows the **design** angles. Download **Loaded sections CSV** to see how the moving rotor actually meets the modeled wind. **Power curve CSV** includes rejected samples for diagnosis. **Polars CSV** contains the embedded lift and drag predictions.

<details>
<summary>How the native solver works and where to be cautious</summary>

**Wind.** Footprint calculations below screen for clearance. For the performance calculation we need a continuous velocity field. Only the center speed V and volume flow Q are known or assumed, so many profiles are possible. These two idealizations integrate to Q.

- Closed section of width W and height H, with coordinates measured from the center. Use U = V [(1 − 2|x|/W)(1 − 2|y|/H)]ᵖ with p = √(VWH/Q) − 1. Integration gives VWH/(1+p)². A uniform profile is the p = 0 limit.
- Open round jet. Use U = V exp(−πVr²/Q), integrated over an infinite plane. Unknown Q defaults to VWH as an equivalent flow estimate. This assumes a developed jet. A near-fan wake, swirl, ambient uniform wind or an off-center outlet can violate this assumption.

Integrate ½ρU³ over the nominal disk with 100 equal-area rings and 48 angles per quadrant. Neither model solves wall feedback from the loaded rotor, turbulence or unsteady flow. A measured edge distance affects sizing, not a full velocity map.

**Airfoil.** [polar.py](../polar.py) generates the four polar tables offline using [NeuralFoil](https://github.com/peterdsharpe/NeuralFoil) 0.4.10, xlarge, Ncrit 9 and the closed-tail geometry. These 2,688 predictions are not measured data. Interpolate linearly in attack (−25° through +30°, 1° steps) and log Reynolds number (12 levels, 5,000 to 800,000). Beyond that range hold Re at the nearest endpoint and blend over 15° outside the angle table toward approximate flat-plate coefficients Cl = 0.9 sin(2α), Cd = 0.02 + 1.8 sin²(α). Extension flags and model confidence are diagnostics. Even high confidence does not establish physical accuracy, especially at low Re. The sizing Cl field controls automatic chord only.

**Blade element momentum.** For each core-speed tip speed ratio λ from 0.5 to 12 in steps of 0.25, use 32 radial midpoints and six angles in a quadrant with reflection symmetry. At each cell iterate axial induction a and wake rotation a′ using local wind U and chord c.

    Wrel = hypot(U(1−a), ωr(1+a′))
    φ = atan2(U(1−a), ωr(1+a′))
    α = φ − section pitch
    Cn = Cl cos φ + Cd sin φ
    Ct = Cl sin φ − Cd cos φ
    σ = 3c/(2πr)
    k = σ Cn/(4F sin²φ)           a = k/(1+k)
    k′ = σ Ct/(4F sin φ cos φ)    a′ = k′/(1−k′)
    ring torque = ½ρ Wrel² × 3c Ct r Δr

F combines Prandtl hub and tip losses. Above k = 2/3 use the [Buhl high-induction relation](https://doi.org/10.2172/15016819). Start with 30% relaxation, dropping to 10% after 100 iterations, bounding a to [−0.2, 0.95] and a′ to [−0.5, 1]. Stop when both bounded update residuals are below 0.00001 or after 300 iterations. A bounded solution can be physically unreliable. Average torque across angles, sum rings, then multiply by angular speed. Cₚ uses the integrated disk wind power.

**Load matching.** For each gear train below, find the highest-speed stable intersection between the linearly interpolated rotor torque and the reflected generator torque (electrical demand including winding and gear losses divided by rotor angular speed). Skip intersections bracketed by failed samples. Add the supported peak to the torque samples and re-solve stage leaders at their loaded RPM. Refine the crossing samples for up to four passes. Reject that stage result on nonconvergence or over 5% shaft-power discrepancy. The search does not retry runners-up within a rejected stage. Negative-power samples are available in the CSV. The best reported ratio is conditional on these assumptions and the discrete speed and gear search. A stable crossing does not guarantee startup.

</details>

### Find the usable flow region

1. With the rig operator, traverse the empty test plane on a grid. Include the center, four edges, corners and proposed tip path. Use the competition fan setting and record repeated readings at each location.
2. Compare local mean speed with core speed. With a sufficiently fast sensor, compute turbulence intensity as the standard deviation of axial speed divided by its local mean. A slow handheld meter can miss fluctuations. As an example screening rule, flag speed deviations above 5% or intensity above 5%. Agree thresholds with the operator.
3. Mark the largest centered clean region. Measure how far inward each bad edge extends. Enter the **largest** distance under Flow edges → Use measured edge. For a round jet include the inward distance from the jet rim. The model applies one conservative width on all sides. Check interior wakes separately. A single edge distance cannot describe a wake through the middle.
4. Check the highlighted footprint. Allow additional mechanical margin for flex, mounting and measurement error. Verify tunnel depth, upstream obstructions and downstream clearance separately.

<details>
<summary>Flow and footprint equations</summary>

Use metres, seconds and m³/s. One CFM is 0.0004719474432 m³/s. Flow is the integral of axial speed over area. Wind power is ½ρ times the integral of speed cubed over the disk for steady axial flow. They are different integrals. Multiplying disk wind power by total tunnel flow would count the air twice.

**Closed tunnel.** Assume a constant core speed V and a linear rise from zero to V over a band d on each wall. Multiply the horizontal and vertical profiles at corners. The integral gives Q = V(W − d)(H − d). For known Q, solve the smaller root

    d = (W + H − √((W − H)² + 4Q/V)) / 2

The model rejects Q above VWH or an inferred band that leaves no room. A speed deficit alone does not measure turbulence. For an unmeasured edge, screen with the largest of d, 5% of the smaller box dimension and two approximate smooth flat-plate boundary layer thicknesses. For upstream wall length x, Reₓ = ρVx/μ, use 5x/√Reₓ and 0.37x/Reₓ^0.2. These laminar and turbulent estimates assume negligible pressure gradient and idealized development from a leading edge. Real contractions, screens, roughness and merging layers can invalidate them. The default x is 1 m. With Q unknown, estimate Q from the assumed band. With measured edges, the map replaces the estimates.

**Open air.** With known Q assume a centered circular uniform jet of equivalent radius √(Q/πV). Exclude 20% of that radius for mixing and 10% of the smaller box dimension at each box edge, unless mapped. Without Q, assume uniform supply across the box for Q = VWH and use only the box edge screen. A jet at a distance can spread or entrain more air, so measure at the rotor.

**Fit.** Choose the smallest radius allowed by the diameter cap, the remaining box half-width and half-height, and either the open jet core or the closed tunnel blockage limit √(area cap × WH/π). Subtract mechanical clearance from the box and jet cores. Solve for the nominal tip station by bisection so the farthest tip corner fits. Check all mesh vertices and blade sectors before export. This maximizes span within these geometric assumptions. It does not optimize speed across different diameters.

</details>

<details>
<summary>Automatic chord, generator speed and electrical power equations</summary>

**Shape.** Use three NACA 4408 blades as a printable design candidate. At each radius r, equate annular thrust per unit radius, 4πρrV²a(1−a), to the projected lift of B blades, ½ρB Wᵣ² c Cl cos φ. Here Wᵣ is relative speed, φ is inflow angle and a = ⅓. This gives

    chord = 8πr a(1−a) (V/Wᵣ)² / (B Cl cos φ)

Call this ideal chord c₀. To avoid corners where the packaging limits take over, blend them smoothly using

    c = (c₀⁻¹² + (0.22R)⁻¹² + (1.5r)⁻¹²)^(−1/12)

The exponent 12 is a design choice. This keeps the chord below all three limits while rounding the shoulder. It reduces chord by about 5.6% where two equal limits dominate. The blended geometry departs from the ideal thrust match. Assume Cl = 0.8 at 5° as a placeholder. Check this against low-Reynolds-number polars. The model omits drag, wake swirl and finite blade losses in sizing. Choosing the best airfoil requires comparing measured or validated polars over the actual Reynolds range. The calculation cannot rank airfoils from airflow alone.

**Gearing.** Assume a permanent-magnet DC generator with open-circuit speed constant Kv = 500 RPM/V, winding resistance 2 Ω, resistive load 10 Ω, 92% mechanical efficiency per stage and example screening limits of 5,000 generator RPM and 1 A. Measure Kv from unloaded RPM divided by open-circuit volts. Use manufacturer data for limits. Batteries, rectifiers, controllers and generator friction require different models.

**Basic mode only.** Let N be design rotor RPM, G generator RPM divided by rotor RPM, η total transmission efficiency, and x actual rotor RPM divided by N. Assume peak shaft power P = 0.25 × disk wind power at N. For 0 ≤ x ≤ 2 use a trial power curve P x(2−x). This curve is an assumption independent of the loft. Replace it with measured shaft data for trustworthy optimization.

    Generated EMF = G N x / Kv
    Current I = EMF / (winding resistance + load resistance)
    Required rotor power = D x²
    D = (G N / Kv)² / ((winding resistance + load resistance) η)
    Positive operating point from P x(2−x) = D x² gives x = 2P / (P + D)
    Generator RPM = G N x
    Load watts = I² × load resistance

For fixed efficiency, RPM is proportional to G/(P + kG²), with k = D/G². Its derivative changes sign at D = P. That explains why adding gears eventually slows the loaded generator. At fixed resistance and Kv, the fastest feasible generator also produces the most load power in this model.

**Both modes.** Compare direct drive and every unordered combination of one to three stages with 21–80 tooth drivers turning 20-tooth pinions. Multiply stage ratios and efficiencies. Reject excess generator speed or current, then maximize loaded RPM. Gear order is equivalent only under the assumed constant losses. Check actual center distances, tooth loads, shaft strength, startup, open-circuit runaway and permissible rotor speed separately. Never rely on electrical load alone to prevent overspeed.

Run [validate.py](../validate.py) with Python 3, Playwright and Chromium to reproduce the numerical checks. Install `cadquery-ocp` to also import and validate both automatic and manual STEP solids.

</details>

### Follow the original 550 mm example

The rest of this guide uses the original **manual taper** for easy hand calculations. To reproduce it approximately, disable Include pin socket for this bare airfoil example, set the disk cap to 30%, maximum diameter to 550.82 mm, and Chord to Manual with 60 and 20 mm endpoints. Keep the initial box and wind. These settings illustrate the original geometry, including the tip corners. Use the actual limits for your build.

## 1. Start with the test rig

Write down the scoring formula, maximum **assembled** diameter, blade count rules, shaft and hub dimensions, generator, permitted load, wind settings, start procedure and time limit. Ask for the rig's speed limit and shutdown procedure. If your rules differ from this example, use your rules.

| Manual example | First prototype | How to choose yours |
|---|---:|---|
| Tunnel width × height | 3,000 × 3,000 mm | Measure the test section at the rotor. This example uses a 3 m square tunnel. |
| Wind speed | 5 m/s | Use the organizer's reference speed. If allowed, map the empty test section at the center and around the disk. |
| Rotor radius R | 275 mm | Shaft center to nominal tip. Leave room for corners, mounting error and flex. |
| Airfoil start H | 25 mm | Shaft center to where the airfoil begins. The exposed span is R − H = 250 mm. |
| Blades | 3 | Start with three identical blades spaced 120° apart. |
| Tip speed ratio λ | 4 | A first trial for this rotor. If you know the generator's useful loaded RPM, work backward below. |
| Root → tip chord | 60 → 20 mm | A straight taper that is easy to change and measure. |
| Target attack / pitch offset | 5° / 0° | Trial settings. Use the same offset on every blade. |

**Check fit twice.** A centered 550 mm disk leaves 1,225 mm per side. The example's square-cut tip corners sweep about **550.8 mm** in diameter. If 550 mm is a hard limit, reduce R and measure the assembled sweep. The calculator checks the aerodynamic mesh only.

**Check the tunnel separately.** The nominal disk area is πR² = 0.2376 m². Divide by the tunnel area (9 m²) to get **2.64% blockage**. Walls can accelerate air around the rotor and bias the result. Ask the operator about permitted size and corrections. Record the ratio and compare designs in the same setup. A width rule alone cannot guarantee clean flow.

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

Blade Lab starts at 41 stations and doubles the interval count, using at least 81 stations. It compares the chord and all 120 section outline points at each new midpoint with linear interpolation between its neighbors. Refinement stops when the largest change is at most 0.005 mm, or at 641 stations with a warning if the target is missed. This is a sampling check, not a manufacturing tolerance or a bound on every point of the STEP surface.

For the original 4408 with optimization off, the largest midpoint chord changes at 321 stations are below 0.005 mm. The STEP loft uses a natural cubic spline along the span so slope and curvature stay continuous through station boundaries.

Blade Lab samples the span at equal intervals. It scales a **NACA 4408** section at each one. The first 4 means the centerline bows by 4% of chord, the second 4 puts that maximum at 40% back from the nose, and 08 gives about 8% maximum thickness. At the 20 mm tip that's only **1.6 mm** at the thickest point.

In the manual example, select the station at 193.75 mm radius. It's 67.5% along the exposed blade and 70.5% of the way out from the shaft. Those percentages use different starting points.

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

**What changes what?** Changing chord changes thickness and Re. The calculator fixes blade count at three. Chord changes do not recalculate the assumed slowdown. At fixed geometry and λ, doubling wind speed doubles target RPM and Re while leaving the designed twist unchanged. Adding 2° offset increases pitch everywhere and reduces modeled attack from 5° to 3°. Real RPM can change too.

The manual taper is a starting geometry. Neither mode verifies blade strength or predicts startup.

### Put a ceiling on expectations

Wind power crossing the nominal disk is ½ × density × πR² × wind speed³ = **18.2 W**. In uniform, unconfined flow the ideal Betz limit is 16/27 of that, about **10.8 W** of shaft power. Real blades, bearings and the generator cost more. A confined tunnel can distort this comparison. Use measured output for scoring.

## 4. Turn the shape into a part

1. **Download Blade STEP for CAD.** It contains one solid in millimetres with two cubic spline surfaces through all computed stations and an optional pin socket at the root. Check the total part length against the calculator and measure the final sweep in CAD. Curves between samples can extend slightly beyond the mesh. The sharp trailing edge and root need fabrication work. The CSV lists stations and the optional STL is a triangulated version. Import STL as mm. The original repository STL uses a different scale and geometry.
2. **Orient the blade.** In the export, +Z runs from shaft toward tip, +Y points downstream and the blade travels toward −X at this position. The quarter-chord line is the stacking axis. The rounded nose leads. At positive pitch the nose sits upstream of the tail. Rotate copies around Y by 360° divided by blade count. Mirroring just one blade reverses its handedness.
3. **Fit the blade to the central hub.** The default STEP and STL include a Ø12 mm root boss with a nominal Ø6 mm blind bore, 6 mm deep along +Z. Insert the pin from the shaft side. The 8 mm barrel leaves 2 mm behind the socket before a 12 mm cubic blend tangent to both the barrel and airfoil. The boss starts at the outer radius of the central hub. For a 25 mm hub radius the mounting face is at 25 mm, the blind bore ends at 31 mm, the barrel ends at 33 mm and the airfoil starts at 45 mm. The mount takes up 20 mm of the available blade span without reducing hub size or increasing tip radius. The central hub, shaft and pin are separate parts you must size to fit. Check pin clearance at the shaft, pitch alignment and the transition for stress concentrations. The solver and station CSV cover the aerodynamic span only. Uncheck **Include pin socket** for the bare loft.
   - **Calibrate before pressing.** Print a sample in the same orientation and measure the actual pin and bore. The bore offset changes diameter, so −0.05 mm produces a 5.95 mm CAD bore. Zero offset gives nominal dimensions with no designed interference. No single offset guarantees a press fit on every printer.
   - **Retain the blade mechanically.** A round friction fit can slip in pitch or pull free. Provide independent retention against rotation and radial pullout, verify the assembly with the supervisor and test behind containment.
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
