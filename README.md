![Blade Lab — A field guide to designing a 3D-printed horizontal-axis wind turbine by Arman Arghavani](docs/cover.svg)

**[Get Blade Lab](blade-lab.html)**　·　[First principles](#first-principles)　·　[Inputs](#input-reference)　·　[Worked example](#the-3-m-tunnel)　·　[Print and test](#from-step-to-the-tunnel)

# Design a blade for the load it will turn

Connect a resistor to a spinning generator and listen. The rotor slows as current starts to flow. That change in speed changes the angle at which air meets every part of the blade.

This is why the blade, gears and generator belong in the same calculation. In this guide you'll design a three-blade rotor, trace the wind's energy all the way to a resistor, then export one blade as a **STEP solid** for fabrication.

## Your first design

1. **Open [blade-lab.html](blade-lab.html).** On GitHub, choose **Download raw file** and open the saved HTML in a browser. The calculator works offline.
2. **Select Reset example.** Let the search finish. The example uses a 3 m square tunnel, a 550 mm rotor limit and 5 m/s wind. Look for **NACA 2408** and about **4.86 W**.
3. **Choose the score.** For a contest measuring watts across a resistor, select **Load power**. To compare how efficiently rotors capture wind, select **Peak efficiency**. If the score is energy, also time how long each design takes to start.
4. **Replace the example inputs** with your rules, tunnel measurements and generator data. Each valid edit triggers a recalculation. Wait for the search to finish before comparing designs or exporting.
5. **Save a pair of files.** Choose **Blade STEP** for the shape and **Station CSV** for its dimensions. Record the inputs, winning settings and gear teeth alongside them.

> **Read the selection above the preview.** With optimization on, the controls describe your starting blade. The preview and downloads show the best design found in a finite search. Turn optimization off to test a specific shape.

## First principles

### How much wind can you use?

Imagine a one-second slice of air passing through the circle traced by the tips. At 5 m/s the slice is 5 m long. Multiply that length by the circle's area and you have a volume. Multiply by air density and you have the mass passing through each second.

| Quantity | Calculation | What it tells you |
|---|---|---|
| Swept area | A = πR² | Doubling radius gives four times the area. |
| Mass per second | ṁ = ρAV | Faster wind brings more air through the disk. |
| Energy per kilogram | ½V² | Each kilogram also carries more energy. |
| Wind power | **P = ½ρAV³** | Doubling uniform wind speed gives eight times the available power. |

Use metres, seconds and kilograms. Blade Lab assumes air density **ρ = 1.225 kg/m³**. For uneven flow, Engineering mode adds up the power from small patches using the local speed cubed. A fast central stream and a uniform breeze can carry the same volume per second and very different power.

A rotor has to leave air moving downstream. The ideal limit for a rotor in uniform, unconfined flow is **16/27 ≈ 59.3%**. The fraction a rotor actually captures is its **power coefficient**, Cₚ = shaft power ÷ wind power. A tight tunnel can distort that comparison.

### Why does the blade twist?

Draw a dot near the shaft and another at the tip. Turn the rotor once. Both dots complete one circle in the same time. The tip travels much farther, even though both sections see roughly the same approaching wind.

![Three sections at equal scale. From root to tip, chord changes from 59.2 to 49.3 to 29.5 mm and pitch falls from 35.3 to 7.9 to 2.2 degrees.](docs/twist.svg)

The **airfoil** is the shape you see when you slice across a blade. Its **chord** is the straight line from the rounded nose to the thin trailing edge. The dotted line represents the plane of rotation. The orange arrow shows the air moving relative to the section.

- **Inflow angle φ** measures the arrow's angle to the plane of rotation.
- **Pitch β** measures the chord's angle to that plane. The change in pitch from root to tip is **twist**.
- **Angle of attack α** is the difference, **α = φ − β**. At midspan, 13.9° of inflow minus 7.9° of pitch gives 6° of attack.

Lift acts across the relative flow. Drag acts along it. The part of their combined force that pulls the blade around the circle produces **torque**. Force applied farther from the shaft has more leverage. The outer blade also meets air faster, so it can do substantial work with a narrower chord. Too much attack can separate the flow from the surface and stall the section.

<details>
<summary><strong>Work out the midspan angle by hand</strong></summary>

The **tip speed ratio** λ is tip speed divided by core wind speed. At the selected design ratio of 4.625, the tip travels at 4.625 × 5 = 23.125 m/s. Divide by the nominal radius of 0.27411 m to get angular speed ω ≈ 84.36 rad/s. Multiply by 60/(2π) to get **806 RPM**.

At radius r = 0.15955 m, the blade moves sideways at ωr ≈ 13.46 m/s. For initial sizing, assume the rotor slows axial wind by one third and ignore wake rotation. The axial speed is then 3.33 m/s. The two velocities form a right triangle.

**φ = arctan(3.33 / 13.46) ≈ 13.9°**. Subtract the target attack to set pitch. Repeat at each radius. The engineering solver then estimates local slowdown and wake rotation with the actual blade under load.

</details>

### What sets the running speed?

Shaft power equals **torque × angular speed**. A gearbox can trade torque for speed. Each mesh also loses some power. As the generator spins faster, its voltage rises. With a fixed resistor, more current flows and the generator pushes back harder.

The rotor settles where driving and resisting torque balance. On the power curve, the **blue ring** marks the best supported aerodynamic efficiency. The **gold dot** marks where the rotor runs with the selected gears and load. The blade's **design ratio** is a third number, used to draw the blade.

> **If the gold dot moves away from the peak**, check the current and RPM limits first. Then compare gear stages and try **Load power**. If the rules allow a different resistor, the optional **Use … Ω** button applies the suggested load and reruns the calculation. Check the real component ratings before testing.

## Input reference

Start with the conditions you can measure. The defaults below reproduce the example. Open each group as you reach it in the calculator.

<details>
<summary><strong>01　Model, goal and wind</strong> · Define the experiment</summary>

| Control | Default | How to choose |
|---|---|---|
| Model | Engineering BEM | Use the iterative blade element momentum model to compare geometry. Basic uses an assumed efficiency curve for quick estimates. |
| Optimize blades | On | Available with Engineering BEM and Auto chord. Switch off to isolate one change. |
| Blade goal | Peak efficiency | Rank blades by peak Cₚ, or choose Load power to rank them by delivered watts with the entered load. |
| Flow setup | Closed tunnel | Choose closed for walls around the rotor. Choose Open jet / air for an exposed fan stream or free air. |
| Box width / Box height | 3000 / 3000 mm | Enter the clear dimensions across the wind at the rotor, before edge allowances. |
| Core wind | 5 m/s | Average readings in the steady central region with the rotor removed. |
| Airflow | Estimate | Choose CFM (cubic feet per minute) or m³/s if you know the volume flow at this plane. |
| Volume / time | Shown for known flow | Enter Q in the selected units. 1 m³/s ≈ 2,119 CFM. A fan's free-air rating can overstate installed flow. |

**Measure Q with a grid.** Divide the empty test plane into equal rectangles. Average the forward velocity at each centre over time. Multiply each reading by its rectangle's area in m² and add the results. For example, a 9 m² tunnel averaging 4.5 m/s carries 40.5 m³/s, even if the core reads 5 m/s.

Estimate uses a wall deficit in a closed tunnel and core speed × box area in open air. Engineering approximates the distribution with a closed-section power law or an open Gaussian jet. Speed and volume alone cannot reveal turbulence or an off-centre fan wake.

</details>

<details>
<summary><strong>02　Flow edges &amp; clearance</strong> · Find the usable disk</summary>

| Control | Default | How to choose |
|---|---|---|
| Upstream wall | 1000 mm | In a closed tunnel, measure from the start of the straight test section to the rotor. This helps estimate the slow layer along the walls. |
| Disk area cap | 10% | Maximum swept area divided by tunnel area. This adjustable blockage screen cannot correct wall interference. |
| Use measured edge | Off | Enable when you have mapped the edges. This replaces the automatic exclusion band. |
| Worst edge | 50 mm when enabled | Traverse inward from all four sides. Enter the largest distance needed to reach steady, reasonably uniform flow. |
| Max diameter | 550 mm | Enter the competition limit on the full rotating envelope. |
| Side margin | 10 mm | Extra radial clearance inside the usable box or jet. Reduce Max diameter separately if your rule needs tolerance. |
| Hub radius | 25 mm | Shaft centre to the outer face of the central hub. Measure radius, half the diameter. |

Read **Usable footprint** to see which limit wins. In a closed tunnel the allowed radius is the smallest of half the diameter limit, half the shorter box side minus edge and margin, and √(area cap as a fraction × box area / π). A known open jet also imposes a jet-size check.

The automatic band starts at 5% of the shorter side in a tunnel or 10% in open air. Wall growth or a flow deficit can increase the closed-tunnel estimate. These are screening assumptions. A small centred rotor may fit easily in both setups, so changing setup can leave its size unchanged.

</details>

<details>
<summary><strong>03　Rotor &amp; airfoil</strong> · Control chord and twist</summary>

| Control | Default | How to choose |
|---|---|---|
| Starting NACA | 4408 | Choose 4408, 4412, 2408 or 6409. In 2408, maximum camber is 2% of chord at 40% of chord and maximum thickness is about 8%. Camber describes the bend in the section's centreline. |
| Design speed ratio | 4 | Target λ for drawing the blade. Raising it generally reduces pitch and narrows Auto chords. |
| Sizing Cl | 0.8 | Assumed lift coefficient for initial chord sizing. Higher values request less chord. Engineering computes running lift separately. |
| Attack | 5° | Target angle relative to the local flow during sizing. Compare nearby angles before assuming more is better. |
| Pitch offset | 0° | Adds pitch along the blade. At fixed inflow, +1° reduces attack by 1°. |
| Min thickness* | 1 mm | Screens search candidates by nominal maximum section thickness. Inspect the thin trailing edge separately in your slicer. |
| Chord | Auto | Auto balances the desired thrust on each ring against blade lift and limits width to fit. Manual uses a straight taper and disables shape search. |
| Root chord / Tip chord | 60 / 20 mm | In Manual, set the width at the first aerodynamic section and at the tip. |

**Try one controlled change.** Turn optimization off, set Manual and compare 60 → 20 mm with 60 → 30 mm. Keep wind, generator and load fixed. Check whether the wider tip helps shaft torque enough to offset its extra drag. Record loaded watts and the gear pair selected in each run.

</details>

<details>
<summary><strong>04　Blade root joint</strong> · Reserve space for the pin</summary>

| Control | Default | How to choose |
|---|---|---|
| Include pin socket | On | Adds a 12 mm diameter boss outside the hub. Its 8 mm barrel blends into the blade over 12 mm. The solver excludes all 20 mm from the lifting span. |
| Bore offset | 0 mm | Adds to the nominal 6 mm bore diameter. −0.10 mm requests 5.90 mm. Depth stays 6 mm. Print a fit sample first. |

The socket opens toward the shaft. The separate hub keeps its full radius. With the socket off, the airfoil starts at the hub face and you must design your own attachment.

</details>

<details>
<summary><strong>05　Generator &amp; load</strong> · Match the actual hardware</summary>

| Control | Default | How to choose |
|---|---|---|
| Peak power coeff. | 0.25 | Basic only. Enter the assumed fraction of wind power reaching the rotor shaft at peak. |
| Kv | 500 RPM/V | Spin the disconnected permanent-magnet DC generator at a known safe speed. Divide RPM by open-circuit volts. |
| Winding | 2 Ω | Internal resistance. Use the data sheet or measure with the generator disconnected and stationary, accounting for meter leads. |
| Load | 10 Ω | External resistor across the terminals. Use the contest value and check its wattage rating. |
| Efficiency / stage | 0.92 | Fraction of power retained per mesh. Two stages retain 0.92² ≈ 85%. |
| Max gen RPM | 5000 | Set a conservative operating ceiling from the generator and drivetrain ratings. |
| Max current | 1 A | Use a continuous limit suitable for the generator, wiring and load. |

The calculator compares direct drive and up to three speed-increasing stages. With fixed resistance, increasing generator RPM raises both current and predicted watts. A ratio that demands too much torque can slow the rotor enough to lose that advantage. The model assumes a resistive load. Batteries, rectifiers and regulated converters need their own electrical models.

</details>

## The 3 m tunnel

Reset the example and keep **Peak efficiency** selected. The search screens 44 shapes and selects **NACA 2408**, a design ratio of **4.625** and **6°** attack. The predicted peak Cₚ rises from 0.360 to 0.391. That improvement applies to aerodynamic efficiency. Check the electrical result separately.

### Read the drawing from the shaft out

| Landmark | Radius from shaft | What occupies the space |
|---|---:|---|
| Hub face | 25 mm | Separate central hub |
| First airfoil | 45 mm | 8 mm barrel plus 12 mm blend beyond the hub |
| Last airfoil station | 274.11 mm | **229.11 mm** of lifting span |
| Outermost rotating corner | 275 mm | Fits the 550 mm diameter limit |

The blade part measures **249.11 mm** from hub face to last station. Its outer corner sweeps slightly farther because the tip has width. The entire rotor occupies only about **2.6%** of the 3 m × 3 m section. Here the competition diameter sets the size.

### Follow the power through the drivetrain

![Power falls from 17.61 W of wind to 6.893 W at the shaft, 5.834 W after gears and 4.862 W at the load.](docs/power.svg)

The design speed is 806 RPM. Under load the rotor turns at **770 RPM**, nearly matching its aerodynamic peak at λ ≈ 4.42. Open the 3D gearbox view and separate the stages. Follow the first small gear along its shaft to the second large gear. Those two turn together.

| Drive | Tooth pairs, driver → driven | Generator speed | Load power |
|---|---|---:|---:|
| Direct | Same shaft | 1,567 RPM | 0.68 W |
| One stage | 80 → 20 | 4,013 RPM | 4.47 W |
| **Two stages** | **41 → 20, then 53 → 20** | **4,184 RPM** | **4.86 W** |

Multiply the ratios, (41/20) × (53/20) = **5.4325×**. Each row has its own rotor speed because each drive changes the torque the generator demands. The 3D layout illustrates the shafts and meshes. Size the teeth, bearings and housing for real loads before building.

**Check the electrical estimate with a calculator**

1. Generated voltage ≈ 4,184 RPM ÷ 500 RPM/V = **8.37 V**.
2. Current ≈ 8.37 V ÷ (2 Ω winding + 10 Ω load) = **0.697 A**.
3. Terminal voltage ≈ 0.697 A × 10 Ω = **6.97 V**.
4. Delivered power = I² × load resistance ≈ **4.86 W**. About 0.97 W heats the winding.

This is a **steady-state prediction** after spin-up. Holding 4.86 W for 60 seconds delivers about **292 joules**. For a timed run that includes startup, record voltage and current throughout and add up V × I × elapsed seconds for each short interval.

> **Why more wind can leave watts nearly unchanged**  
> At the example's 5,000 RPM ceiling, generated voltage reaches 10 V. With 12 Ω total resistance that allows 0.833 A, below the 1 A limit. The 10 Ω load can therefore receive at most about **6.94 W** within these settings. Extra wind cannot raise this ceiling. The real rotor can still overspeed if the load disconnects.

## From STEP to the tunnel

### 1　Inspect the solid

Open **Blade STEP** in CAD with millimetres selected. Confirm one solid, check the part length and measure the blind socket. **STL** is a unitless triangle mesh intended here for import in millimetres. Keep the STEP as your editable reference.

For the exported blade, **+Z** points toward the tip, **+Y** points downstream and the blade travels toward **−X** at that position. The rounded nose leads. Pattern three identical blades **120° apart around Y**. Keep their handedness and pitch identical. Check hub clearance, the entire swept envelope and the printer's build volume.

### 2　Make a joint sample first

Print the socket and a short length of the blend in the intended orientation. Test the actual 6 mm pin to 6 mm depth. A tight fit can split the boss along layers. A loose fit can change blade pitch. Adjust the bore offset from the sample, then verify it again.

**Provide independent mechanical retention against pullout and rotation.** The calculator does not establish a safe joint, material, RPM or overspeed limit. Have a supervisor review the assembly and containment before spinning it.

### 3　Protect the airfoil

Inspect the sliced nose and trailing edge layer by layer. If the slicer drops the tail, give it a printable thickness in CAD and record the change. Keep the seam away from the leading edge. Smooth ridges evenly without flattening the nose or rounding away the tail.

Material matters through stiffness, strength and mass. A flexible blade can twist under load and change its attack. Rough print lines can change where the thin layer of air touching the blade becomes turbulent or separates. Print the set in matching orientations, compare mass and balance the assembled rotor.

### 4　Run a fair test

Use a guard, a remote shutdown and a supervised low-speed start. Keep everyone out of the rotor plane. Stop for vibration, rubbing, movement at the root or unexpectedly high speed.

| Run | Core m/s | Load Ω | Start time s | Rotor RPM | Load V | Current A | Watts |
|---|---:|---:|---:|---:|---:|---:|---:|
| Model | 5 | 10 | Unknown | 770 | 6.97 | 0.697 | 4.86 |
| Prototype A | | | | | | | |
| Prototype B | | | | | | | |

Repeat each run at least three times under the same conditions. Measure voltage **across** the load and current **in series**, or use V²/R for a known resistor. Compare averages and the spread between runs. If two designs differ by less than that spread, you have little evidence that one wins.

**If the rotor struggles to start**, check bearing friction, gear alignment and generator resistance to turning. **If RPM agrees but watts are low**, recheck Kv, winding resistance and the warm load resistance. **If both are low**, revisit the wind map, blade orientation, finish and pitch before printing another set.

## How much to trust the result

Blade Lab helps choose which prototypes to build. It estimates steady operation with a simplified wind field and simulated airfoil data. It cannot certify strength, predict startup or resolve a turbulent tunnel wake.

<details>
<summary><strong>Inside the engineering model</strong> · Flow, airfoil data and numerical checks</summary>

**Local flow.** At each blade section the solver combines axial wind slowed by the rotor with tangential motion and wake rotation. The relative speed W, chord c and air viscosity μ set the Reynolds number, Re = ρWc/μ. Use c in metres and μ = 0.000018 Pa·s. Short printed chords often operate at low Re, where small surface changes can strongly affect drag.

**Airfoil data.** A polar lists lift and drag coefficients at different angles of attack. [polar.py](polar.py) generates the embedded [NeuralFoil](https://github.com/peterdsharpe/NeuralFoil) predictions for four profiles, 12 Reynolds numbers from 5,000 to 800,000 and angles from −25° to +30°. Treat extensions beyond that range with particular caution.

**Blade element momentum.** The model divides the rotor into 32 rings and samples six angles per quadrant using symmetry. It iterates between blade forces and changes in airflow, accounting for hub and tip losses and high rotor loading. It adds the ring torques and multiplies by angular speed to obtain shaft power. The gear search balances that power against electrical demand and gear losses.

**Audit the result.** Rust marks flag unconverged samples. The plot omits negative power. Inspect **Power curve CSV** for the speed sweep, **Loaded sections CSV** for local conditions and **Polars CSV** for lift and drag. An unavailable operating point means the search found no supported match within its limits. [validate.py](validate.py) checks numerical behaviour and can check exported solids. Physical testing is still needed.

</details>

### Further reading

- [U.S. Department of Energy · Small Wind Guidebook](https://windexchange.energy.gov/small-wind-guidebook) — swept area, wind energy and the Betz limit.
- [NASA Glenn · Reynolds number](https://www.grc.nasa.gov/www/k-12/airplane/reynolds.html) and [University of Illinois · Low-speed airfoil tests](https://m-selig.ae.illinois.edu/uiuc_lsat.html) — why model-scale airfoils need special care.
- [PDAS · NACA camber](https://www.pdas.com/naca456mean2.html) and [thickness](https://www.pdas.com/naca456thick4.html) — how the section coordinates are built.
- [Wind tunnel blockage](https://doi.org/10.1016/j.expthermflusci.2010.12.005) and [Buhl's high-induction correction](https://doi.org/10.2172/15016819) — two limits of simplified rotor theory.

---

**Arman Arghavani**　·　[Earlier tutorials and original files](archive/README.md)　·　[License](LICENSE)
