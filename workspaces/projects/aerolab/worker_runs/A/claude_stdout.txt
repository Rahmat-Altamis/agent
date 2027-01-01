# 1. Findings

**Scope and epistemic status.** This is a defensible *specification* for Level 1 (analytical, lumped-coefficient) calculations and for supplying loads to a Level 2 simplified vehicle model of an F1-inspired car. It is **not** real F1 data: every coefficient below is a *modeling choice* chosen to be physically plausible in magnitude and to be replaceable by CFD/wind-tunnel calibration later. Known physics (dynamic pressure, force–coefficient relations, Reynolds number, pressure-coefficient integration, incompressible-flow limits) is separated from heuristic parameterizations (ground effect, balance shift, drag–downforce coupling), which are labeled as such wherever they appear.

**Locked sign conventions (must be fixed in code and never silently flipped).**

- Coordinate system: \(x\) forward, \(y\) left, \(z\) **up**. Speed \(V\ge 0\) is the magnitude of the relative airflow speed; the car moves into still air at speed \(V\) (equivalently, air approaches at \(V\) from the front).
- **Drag** \(D>0\) is a magnitude opposing motion: the aerodynamic force on the car in \(x\) is \(F_x=-D\).
- **Lift coefficient** \(C_L\) follows the aeronautics convention: \(C_L>0\) produces an *upward* force, \(F_z=+qA_{\rm ref}C_L\).
- **Downforce** is the negative of lift for this car. Define the downforce coefficient as a *positive* number for a downforce-producing car:
  \[
  C_{\rm DF}\equiv -C_L>0,\qquad F_{\rm DF}=qA_{\rm ref}C_{\rm DF}>0\ \text{(downward)},\qquad F_z=-F_{\rm DF}.
  \]
  The single most common F1-modeling error is quoting "\(C_L=3.5\)" while treating it as downforce in a formula that assumes upward lift. The interface therefore returns `downforce_N` (positive down) and `lift_up_N = -downforce_N` explicitly, and stores only \(C_{\rm DF}>0\) internally. Any imported dataset using signed \(C_L\) must be converted once, at ingestion, by \(C_{\rm DF}=-C_L\), with a unit test on the sign.
- **Aerodynamic balance** \(B_f\in[0,1]\) is the fraction of total downforce acting at the front axle. Centre of pressure (CoP) and balance are the same information expressed two ways and must not both be imposed independently (see Section 3).

**Headline baseline (illustrative, normalized — not measured F1 data).** With the reference area locked at \(A_{\rm ref}=1.50\ {\rm m^2}\) (declared arbitrary normalization, see Section 2): \(C_{d0}=1.00\), \(C_{{\rm DF},0}=3.50\), aerodynamic efficiency \(C_{\rm DF}/C_d=3.5\), \(B_f=0.40\). These produce, at \(V=50\ {\rm m\,s^{-1}}\) (180 km/h), \(D\approx2.30\ {\rm kN}\) and \(F_{\rm DF}\approx8.04\ {\rm kN}\approx1.02\times\) the weight of an 800 kg car — plausible in order of magnitude for an F1-inspired vehicle and a useful sanity anchor, nothing more.

# 2. Technical justification

**Known physics — dynamic pressure and lumped forces.** For incompressible flow the dynamic pressure is
\[
q=\tfrac12\rho V^{2}\quad[{\rm Pa}={\rm N\,m^{-2}}],
\]
and the lumped aerodynamic loads are
\[
D=qA_{\rm ref}C_d=\tfrac12\rho V^{2}A_{\rm ref}C_d,\qquad
F_{\rm DF}=qA_{\rm ref}C_{\rm DF}=\tfrac12\rho V^{2}A_{\rm ref}C_{\rm DF},\qquad
F_{{\rm lift,up}}=-F_{\rm DF}.
\]
\(C_d\) and \(C_{\rm DF}\) are dimensionless *only relative to the chosen \(A_{\rm ref}\)*. If the reference area changes from \(A_1\) to \(A_2\), coefficients must be rescaled as \(C^{(2)}=C^{(1)}A_1/A_2\) so that forces are invariant; this is an exact algebraic identity, not a calibration. Aerodynamic (downforce) efficiency is the dimensionless ratio
\[
\eta_{\rm aero}\equiv \frac{F_{\rm DF}}{D}=\frac{C_{\rm DF}}{C_d}\qquad(\text{equal }qA_{\rm ref}\text{ cancels}),
\]
baseline \(3.5\), plausible heuristic range \(2.5\)–\(4.5\). Drag power is \(P_D=DV\) (aero only, excluding rolling resistance and drivetrain losses).

**Known physics — Reynolds number, with the reference length stated every time.** 
\[
Re_L=\frac{\rho V L_{\rm ref}}{\mu}=\frac{VL_{\rm ref}}{\nu},\qquad \nu=\mu/\rho.
\]
With \(\rho=1.225\ {\rm kg\,m^{-3}}\), \(\mu=1.81\times10^{-5}\ {\rm Pa\,s}\) (\(\nu=1.478\times10^{-5}\ {\rm m^2\,s^{-1}}\)), two reference lengths are used and **never mixed**: whole-car \(L_{\rm ref}=L_{\rm wb}=3.60\ {\rm m}\) (wheelbase, for global regime statements) and wing-chord \(c=0.40\ {\rm m}\) (for element boundary-layer statements). At \(V=50\ {\rm m\,s^{-1}}\): \(Re_{\rm wb}=1.22\times10^{7}\), \(Re_c=1.35\times10^{6}\) (Section 5). The regime is therefore fully turbulent over most surfaces; laminar–turbulent transition location, separation points, and stall are *not* predicted by Level 1 — they are exactly the quantities that make \(C_d,C_{\rm DF}\) empirical inputs rather than derived outputs.

**Incompressibility limit (known physics).** Mach number \(M=V/a\), \(a\approx343\ {\rm m\,s^{-1}}\): \(M=0.204\) at \(70\ {\rm m\,s^{-1}}\) and \(0.262\) at \(90\ {\rm m\,s^{-1}}\). Incompressible \(q\) is acceptable (\(M\lesssim0.3\)); above \(\sim100\ {\rm m\,s^{-1}}\) a compressibility correction would be needed, which is outside the Level 1 envelope.

**Boundary-layer scale versus ride height (known scaling, used only as a limitation argument).** A turbulent flat-plate estimate \(\delta/x\approx0.37\,Re_x^{-1/5}\) at \(Re_{\rm wb}=1.22\times10^{7}\) gives \(\delta\approx0.37(1.22\times10^{7})^{-1/5}(3.6)\approx0.051\ {\rm m}\) at the rear of the car. This is the *same order* as ride heights of 0.03–0.15 m, so the underbody operates inside/near the boundary layer and wheel wakes; a lumped coefficient cannot resolve this and must absorb it into calibrated \(C_{\rm DF}(h)\) (heuristic, below).

**Modeling choices (heuristic, explicitly not derived).** The following are *parameterizations to be fitted*, with bounded dimensionless gains so the model cannot produce unphysical excursions:

- *Drag–downforce coupling (induced-drag-like).* \(C_d=C_{d,\rm par}+k_iC_{\rm DF}^{2}\), with \(C_{d,\rm par}\in[0.60,0.90]\) (baseline 0.70) and \(k_i\in[0.020,0.050]\) (baseline 0.030, giving \(C_d=0.70+0.030(3.5)^2=1.07\)). The quadratic form is borrowed from lifting-line intuition but is **not** valid theory for a bluff, ground-effect, open-wheel car; it is a monotone, bounded coupling for sensitivity studies.
- *Ground effect / ride height.* With ride height \(h\) (per end: \(h_f,h_r\)), a smooth bounded multiplier
  \[
  G(h)=1+a_{\rm ge}\,e^{-h/h_0}\Bigl[1-s_{\rm st}\,e^{-h/h_s}\Bigr],\qquad C_{\rm DF}(h)=C_{{\rm DF},0}\,G(h),
  \]
  \(a_{\rm ge}\in[0,0.80]\) (0.45), \(h_0\in[0.05,0.15]\ {\rm m}\) (0.08), \(s_{\rm st}\in[0,0.60]\) (0.35), \(h_s\in[0.01,0.04]\ {\rm m}\) (0.02), and the result clipped to \(G\in[0.60,1.80]\). As \(h\to\infty\), \(G\to1\); as \(h\to0\), \(G\to1+a_{\rm ge}(1-s_{\rm st})\), i.e. the second exponential models low-height diffuser stall/choking qualitatively. At \(h=0.07\) m baseline: \(G=1+0.45e^{-0.875}[1-0.35e^{-3.5}]=1.186\) (downforce +18.6%). This curve shape is a *hypothesis*, not a measurement; its parameters are prime CFD/wind-tunnel targets.
- *Rake/pitch.* \(C_{\rm DF}\leftarrow C_{\rm DF}\bigl[1+k_\theta(\theta-\theta_0)\bigr]\), \(k_\theta\in[-0.05,0.15]\ {\rm deg^{-1}}\) clipped so the total multiplier stays in \([0.7,1.4]\). Balance shifts with rake via \(\Delta B_f=k_B(\theta-\theta_0)\), \(|k_B|\le0.02\ {\rm deg^{-1}}\), then \(B_f\) is clipped to \([0.30,0.50]\).
- *Configuration multipliers (e.g. DRS-like).* Bounded scalars \(m_{C_d}\in[0.75,1.00]\), \(m_{C_{\rm DF}}\in[0.65,1.00]\) applied multiplicatively; defaults 1.0 (inactive).

# 3. Proposed implementation

**Interface (Level 1 → Level 2).** A pure function with validated inputs and SI outputs:
`aero_loads(V, rho, h_f, h_r, rake_deg, config) -> {q_Pa, drag_N, downforce_N, lift_up_N, downforce_front_N, downforce_rear_N, Cd, C_DF, B_f, Re_wb, Re_c, flags}`. Validation rules (edge cases): \(V<0\) → use \(|V|\) for \(q\) and apply drag opposing the sign of travel; \(V<0.1\ {\rm m\,s^{-1}}\) → all loads exactly 0 (avoids \(0/0\) in derived ratios); \(\rho\le0\) or non-finite → raise; \(A_{\rm ref}\le0\) → raise; \(h\) outside \([0.02,0.20]\) m → clamp and set a flag (never extrapolate silently); \(B_f\) clipped to \([0.30,0.50]\) with a flag. Coefficients are stored with their \(A_{\rm ref}\); changing \(A_{\rm ref}\) triggers the exact rescaling of Section 2 and a regression test (force invariance to \(<10^{-12}\) relative).

**Front/rear split and balance (single source of truth).**
\[
F_{{\rm DF},f}=B_fF_{\rm DF},\qquad F_{{\rm DF},r}=(1-B_f)F_{\rm DF},\qquad F_{{\rm DF},f}+F_{{\rm DF},r}=F_{\rm DF}\ \text{exactly.}
\]
Level 2 should consume the *axle forces directly* as added normal loads \(\Delta N_f=F_{{\rm DF},f}\), \(\Delta N_r=F_{{\rm DF},r}\); this avoids an independent pitching-moment input. If a CoP is needed for reporting, derive it (do not input it): with \(x\) measured aft from the front axle, \(x_{\rm CoP}=(1-B_f)L_{\rm wb}\) (baseline \(0.60\times3.6=2.16\) m). Imposing both \(B_f\) and an independent moment coefficient \(C_m\) would double-count the same physics and is prohibited by the spec; if \(C_m\) data ever arrive, \(B_f\) must be *derived* from it instead.

**Pressure-distribution curve and consistent integration (no double counting).** Define \(C_p=(p-p_\infty)/q\). For a downforce element define the *downforce pressure-difference curve* over normalized chord \(\xi=x/c\in[0,1]\),
\[
\Delta C_p(\xi)\equiv C_{p,\rm top}(\xi)-C_{p,\rm under}(\xi),\qquad 
\Delta C_p(\xi)=\Delta C_{p,\rm pk}\;4\xi(1-\xi),
\]
a smooth single-suction-peak surrogate (peak \(\Delta C_{p,\rm pk}\) at mid-chord; baseline \(\Delta C_{p,\rm pk}=3.0\) for a strongly loaded element). Its exact integral is \(\int_0^1\Delta C_p\,d\xi=\Delta C_{p,\rm pk}\cdot\tfrac{2}{3}\) (since \(\int_0^14\xi(1-\xi)d\xi=2/3\)), giving an element pressure contribution
\[
C_{{\rm DF},i}^{\rm (press)}=\frac{A_{{\rm plan},i}}{A_{\rm ref}}\int_0^1\Delta C_{p,i}(\xi)\,d\xi ,
\]
and total *either* lumped *or* summed, never both:
\[
\textbf{Rule:}\quad C_{\rm DF}=\underbrace{q\text{-lumped }C_{{\rm DF},0}G(h)\cdots}_{\text{Mode A}}
\ \ \text{XOR}\ \ 
C_{\rm DF}=\sum_i C_{{\rm DF},i}^{\rm (press)}\ +\ C_{{\rm DF},{\rm body\ residual}}\quad\text{(Mode B).}
\]
In Mode B the closure residual \(\bigl|C_{\rm DF}-\sum_iC_i\bigr|\) must be reported and the body residual defined as whatever closes the balance at the reference condition — this prevents the classic error of adding an integrated wing load on top of a total \(C_{\rm DF}\) that already contains it. Pressure integration yields *pressure* force only: viscous (skin-friction/form) effects enter \(C_d\), and any small viscous contribution to vertical force is neglected at Level 1 (stated assumption). Likewise drag from pressure integration, \(C_{d,i}^{\rm (press)}=\frac{A_{{\rm plan},i}}{A_{\rm ref}}\int (C_{p}\text{ axial projection})\), is an alternative estimator for \(C_d\), not an add-on to lumped \(C_d\).

**Bounded parameter set (dimensionless unless stated).**

| Parameter | Symbol | Baseline | Bounds | Status |
|---|---|---|---|---|
| Reference area | \(A_{\rm ref}\) | 1.50 m² | fixed per study; 1.2–1.8 if varied | normalization choice |
| Parasitic drag | \(C_{d,\rm par}\) | 0.70 | [0.60, 0.90] | heuristic |
| Downforce coeff. | \(C_{{\rm DF},0}\) | 3.50 | [2.0, 5.0] (at \(A_{\rm ref}\)) | heuristic |
| Induced-like gain | \(k_i\) | 0.030 | [0.020, 0.050] | heuristic |
| Ground-effect gain | \(a_{\rm ge}\) | 0.45 | [0, 0.80] | heuristic |
| GE height scale | \(h_0\) | 0.08 m | [0.05, 0.15] m | heuristic |
| Stall factor / scale | \(s_{\rm st},\,h_s\) | 0.35 / 0.02 m | [0,0.60] / [0.01,0.04] m | heuristic |
| Front balance | \(B_f\) | 0.40 | [0.30, 0.50] | heuristic |
| Ride heights | \(h_f,h_r\) | 0.07 / 0.09 m | [0.02, 0.20] m (clamp+flag) | input |
| Wheelbase / chord | \(L_{\rm wb},\,c\) | 3.60 / 0.40 m | stated per use | geometry choice |
| Air density | \(\rho\) | 1.225 kg/m³ | [0.90, 1.35], reject \(\le0\) | physics input |

# 4. Identified limitations

**What Level 1 cannot answer (requires CFD and/or wind tunnel, with moving-ground and rotating-wheel capability for the starred items).** (i) The actual \(C_p(\xi)\) shape, suction peak, and separation/stall onset on wings and diffuser — the parabola in Section 3 is a placeholder with the right integral structure only. (ii) The true \(G(h)\) curve, especially the low-\(h\) stall height and hysteresis (*). (iii) Wheel-wake/body interaction, tire squirt and contact-patch effects on underbody flow (*). (iv) Yaw, steer, crosswind, and ride-height-in-braking (dynamic pitch/heave, porpoising-type unsteadiness) — Level 1 is steady, zero-yaw, quasi-static in \(h\). (v) Cooling/internal-flow drag and its interaction with external \(C_d\). (vi) Following-car (wake) degradation of \(C_{\rm DF}\) and \(B_f\). (vii) Whether balance really stays in [0.30, 0.50] across the map; an unstable \(B_f(h,\theta)\) trend is a safety-relevant output, not an input assumption. Until such data exist, quote Level 1 forces with a modeling uncertainty of at least ±20–30% on \(C_{\rm DF}\) and \(C_d\) (a *stated allowance*, not a measured error bar), and never present baseline outputs as F1 performance figures.

**Structural limitations.** Lumped coefficients hide all spatial information: no local loads for structural sizing, no aeroelasticity, no transient response. The \(k_iC_{\rm DF}^2\) drag coupling and exponential ground-effect form can be non-monotonic or wrong-signed outside their fitted neighborhood; bounds and clips mitigate magnitude, not correctness. Reynolds-number dependence of the coefficients themselves is ignored (coefficients are treated as \(Re\)-independent), acceptable only because the operating \(Re\) stays \(\gtrsim10^{6}\)–\(10^{7}\); low-speed pit-lane cases will be less reliable. The flat-plate \(\delta\) estimate is an order-of-magnitude argument, not a boundary-layer model. Compressibility is neglected (valid \(M\lesssim0.3\) only).

# 5. Verification evidence

**Nature of evidence.** The checks below are *independent hand calculations* (closed-form arithmetic from the defining equations, \(\rho=1.225\ {\rm kg\,m^{-3}}\), \(\mu=1.81\times10^{-5}\ {\rm Pa\,s}\), \(A_{\rm ref}=1.50\ {\rm m^2}\), \(C_d=1.00\), \(C_{\rm DF}=3.50\), so \(qA_{\rm ref}=0.91875\,V^2\) N). They verify the specification's internal consistency and implementability; they are **not** code execution results and **not** physical validation — no CFD or experimental data were used. Recommended acceptance tolerance for an implementation: relative error \(<10^{-9}\) on SC1–SC8 (they are exact arithmetic), plus the stated invariance tests.

| # | Check (independent recomputation) | Expected value |
|---|---|---|
| SC1 | Standstill: \(V=0\Rightarrow q=0\) | \(D=F_{\rm DF}=0\) N exactly; no NaN in \(\eta_{\rm aero}\) path (guard \(V<0.1\)) |
| SC2 | \(V=10\) m/s (36 km/h): \(q=\tfrac12(1.225)(100)=61.25\) Pa; \(qA=91.875\) N | \(D=91.9\) N; \(F_{\rm DF}=321.6\) N \((91.875\times3.5)\) |
| SC3 | \(V=30\) m/s (108 km/h): \(q=551.25\) Pa; \(qA=826.875\) N | \(D=826.9\) N; \(F_{\rm DF}=2894.1\) N |
| SC4 | \(V=50\) m/s (180 km/h): \(q=1531.25\) Pa; balance \(B_f=0.40\) | \(D=2296.9\) N; \(F_{\rm DF}=8039.1\) N \(=1.024\times(800\cdot9.81=7848\) N); front \(3215.6\) N, rear \(4823.5\) N, sum \(=8039.1\) N; \(x_{\rm CoP}=2.16\) m aft of front axle; \(P_D=114.8\) kW |
| SC5 | \(V=70\) m/s (252 km/h): \(q=3001.25\) Pa; \(M=70/343=0.204\) | \(D=4501.9\) N; \(F_{\rm DF}=15756.6\) N \(\approx2.01\,g\) equivalent; \(P_D=315.1\) kW; incompressible assumption OK |
| SC6 | Reynolds at \(V=50\): \(Re_{\rm wb}=1.225\cdot50\cdot3.6/1.81\times10^{-5}\); \(Re_c\) with \(c=0.40\) | \(Re_{\rm wb}=1.218\times10^{7}\); \(Re_c=1.354\times10^{6}\); \(\delta_{\rm est}\approx0.051\) m \(\sim h\) (limitation argument) |
| SC7 | Quadratic scaling: \(V=25\) vs \(50\) m/s: \(qA(25)=574.22\) N | \(F_{\rm DF}(25)=2009.8\) N; \(F_{\rm DF}(50)/F_{\rm DF}(25)=4.000\) exactly (\(V^2\) law) |
| SC8 | Pressure integration: \(\Delta C_{p,\rm pk}=3.0\), \(\int_0^1\!4\xi(1-\xi)d\xi=2/3\), element \(A_{\rm plan}=0.60\) m² | \(\int\Delta C_pd\xi=2.00\); \(C_{{\rm DF},i}= (0.60/1.50)(2.00)=0.80\); at \(V=50\), element force \(=0.80\cdot1531.25\cdot1.50=1837.5\) N — to be used *instead of*, never in addition to, the same element inside lumped \(C_{\rm DF}\) (Mode A/B XOR rule) |

**Proposed tests for an implementation (to be run, not yet run).** (T1) Sign test: positive \(C_{\rm DF}\) input yields `downforce_N>0`, `lift_up_N<0`. (T2) Reference-area invariance: recompute SC4 with \(A_{\rm ref}=1.20\) m² and rescaled \(C_{\rm DF}=3.5(1.5/1.2)=4.375\), \(C_d=1.25\); forces must match SC4 to \(<10^{-12}\) relative. (T3) Split conservation: \(F_f+F_r-F_{\rm DF}=0\) to machine precision for randomized \(B_f\in[0.30,0.50]\). (T4) Bounds test: drive \(h\to0.02\) m and \(h\to0.20\) m; \(G\) must remain in \([0.60,1.80]\) with clamp flags set. (T5) Mode-closure test: in Mode B, verify reported residual \(\bigl|C_{\rm DF}-\sum_iC_i-C_{\rm resid}\bigr|<10^{-9}\) and that switching Mode A↔B at the reference condition reproduces SC4. (T6) Edge inputs: \(V=0\), negative \(V\) (drag sign reversal only), \(\rho\le0\) rejection. Passing T1–T6 verifies the *model as specified*; validating the *physics* still requires the CFD/wind-tunnel programme listed in Section 4.
