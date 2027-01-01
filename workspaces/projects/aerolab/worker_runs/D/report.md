# 1. Findings

## 1.1 Scope and classification

This report independently verifies the aerodynamic calculation chain

$$
\rho,\;|\mathbf V|,\;A_{\rm ref},\;C_L,C_D,C_F
\;\longrightarrow\;
q,\;L,\;D,\;F,\;L/D,\;Re
$$

without assuming any particular implementation. Statements are classified as:

- **[Known physics]** — definition, conservation law, or dimensional identity.
- **[Modeling choice]** — convention or approximation that must be documented, e.g. sign convention, reference area, incompressible coefficient use.
- **[Proposed test]** — executable oracle, test vector, or experimental design.

**Principal findings**

1. **[Known physics]** $q=\tfrac12\rho |\mathbf V|^2$, $F=qA_{\rm ref}C_F$, and $Re=\rho |\mathbf V|L_c/\mu$ are dimensionally consistent only in a coherent unit system, canonically SI.
2. **[Modeling choice]** “Lift coefficient” versus “downforce coefficient” is a sign/axis convention, not different physics. The force is unambiguous only when the axis, positive direction, reference area, and angle convention are stated with the coefficient.
3. **[Known physics]** If $L$ and $D$ use the same $q$ and same $A_{\rm ref}$, then $L/D=C_L/C_D$ exactly. If different reference areas are used for the two coefficients, that cancellation is invalid.
4. **[Known physics]** For uncorrelated relative errors, velocity uncertainty enters force with a factor of 2 in relative terms (factor 4 in variance) because $F\propto V^2$.
5. **[Modeling choice]** Wind-tunnel blockage corrections are tunnel- and model-dependent calibrations, not universal physics. Any single-constant correction applied without calibration is an assumption requiring sensitivity reporting.
6. **[Known physics]** A missing coefficient must never silently become $0$, and $0/0$ cases ($V\!=\!0$, $C_D\!=\!0$, $q\!=\!0$ in coefficient back-calculation) are *undefined*, not zero.

## 1.2 Canonical equations and sign conventions

**Reference frame [Modeling choice, mandatory].** Adopt, and require every interface to state:

- Freestream speed $V\equiv |\mathbf V_\infty|\ge 0$ (a magnitude, never signed).
- Wind axes: $\hat{\mathbf e}_D$ = unit vector *in the direction of the drag force on the body*, i.e. downstream, parallel to $\mathbf V_\infty$ as seen by the body; $\hat{\mathbf e}_L$ = perpendicular to $\hat{\mathbf e}_D$ in the symmetry plane, positive *upward away from the ground plane / opposite weight in level flight*.
- Angle of attack $\alpha$: angle from body chord/reference line to $\mathbf V_\infty$, positive nose-up.

**[Known physics] Dynamic pressure**

$$
q \;=\; \tfrac12\,\rho\, V^{2},
\qquad
[q]=\frac{{\rm kg\,m^{-3}}\cdot {\rm m^{2}\,s^{-2}}}{1}
= {\rm kg\,m^{-1}\,s^{-2}} = {\rm Pa} = {\rm N\,m^{-2}} .
$$

**[Known physics] Forces from coefficients**

$$
L = q\,A_{\rm ref}\,C_L,\qquad
D = q\,A_{\rm ref}\,C_D,\qquad
F_i = q\,A_{\rm ref}\,C_{F,i}\;\;(i=x,y,z),
$$
$$
[F]= {\rm Pa}\cdot{\rm m^2} = {\rm N},\qquad [C_L]=[C_D]=[C_{F,i}]=1 .
$$

**Sign rules [Modeling choice, fixed by the frame above]**

| Quantity | Sign rule |
|---|---|
| $C_L>0$ | force in $+\hat{\mathbf e}_L$ (upward lift) |
| $C_L<0$ | downward force (inverted surface / wing in downforce trim) |
| Downforce coefficient $C_{\rm down}$ | defined **positive downward**: $C_{\rm down}\equiv -C_L$ when $C_L<0$; magnitude $F_{\rm down}=qA_{\rm ref}C_{\rm down}=|L|$ |
| $C_D$ | $C_D\ge 0$ for a passive body in steady flow with $\hat{\mathbf e}_D$ downstream; $C_D<0$ implies thrust, a sign error, or an axis error — flag, do not accept silently |
| Axial/normal (body) coefficients $C_A,C_N$ | related to wind axes by rotation through $\alpha$ (below); mixing $C_A$ into a $C_D$ slot is the most common sign/magnitude defect |

**[Known physics] Body↔wind axis rotation** (2-D, $\alpha$ positive nose-up):

$$
\begin{aligned}
C_L &= C_N\cos\alpha - C_A\sin\alpha,\\
C_D &= C_N\sin\alpha + C_A\cos\alpha,
\end{aligned}
\qquad\Longleftrightarrow\qquad
\begin{aligned}
C_N &= C_L\cos\alpha + C_D\sin\alpha,\\
C_A &= -C_L\sin\alpha + C_D\cos\alpha .
\end{aligned}
$$

At $\alpha=0$: $C_L=C_N$, $C_D=C_A$. **[Proposed test]** This identity is an oracle: any transform pair must round-trip to machine precision (§5, T-9).

**[Known physics] Efficiency**

$$
\frac{L}{D}=\frac{C_L}{C_D}\quad (C_D>0),\qquad
\text{glide ratio}=\frac{L}{D},\qquad
P_{\rm aero}=D\cdot V .
$$

$L/D$ is dimensionless. It is **undefined** (not $\infty$, not 0) when $C_D=0$ unless a one-sided limit is explicitly intended; it is $0/0$-undefined at $V=0$ if computed from forces rather than coefficients.

**[Known physics] Reynolds number and viscosity**

$$
Re_{L_c}=\frac{\rho V L_c}{\mu}=\frac{V L_c}{\nu},
\qquad
\nu=\frac{\mu}{\rho},
\qquad
[Re]=\frac{{\rm kg\,m^{-3}\,m\,s^{-1}\,m}}{{\rm kg\,m^{-1}\,s^{-1}}}=1 .
$$

$L_c$ (chord, diameter, length) must be named; $Re$ values with different $L_c$ are not comparable.

## 1.3 Unit system and unit-aware verification without a units library

**Canonical internal system [Modeling choice]: SI only.**

| Quantity | Symbol | SI unit | Dimension $[M,L,T]$ |
|---|---|---|---|
| density | $\rho$ | kg m$^{-3}$ | $[1,-3,0]$ |
| speed | $V$ | m s$^{-1}$ | $[0,1,-1]$ |
| dynamic viscosity | $\mu$ | Pa·s = kg m$^{-1}$s$^{-1}$ | $[1,-1,-1]$ |
| kinematic viscosity | $\nu$ | m² s$^{-1}$ | $[0,2,-1]$ |
| reference area | $A_{\rm ref}$ | m² | $[0,2,0]$ |
| characteristic length | $L_c$ | m | $[0,1,0]$ |
| pressure / $q$ | $p,q$ | Pa | $[1,-1,-2]$ |
| force | $F,L,D$ | N | $[1,1,-2]$ |
| coefficients, $Re$, $L/D$ | $C,Re$ | 1 | $[0,0,0]$ |

**Strategy [Proposed test]** — three layers, no external library required:

1. **Naming layer.** Every variable carries its unit as a suffix in code and in data schemas: `rho_kg_m3`, `V_m_s`, `Aref_m2`, `mu_Pa_s`, `Lc_m`, `q_Pa`, `F_N`. A value named `V_kmh` may only enter through an explicit converter.
2. **Dimension-vector layer.** A minimal in-house `Quantity` type (pseudocode §3) carries `(value, dim=(M,L,T), unit_label)`; arithmetic checks dimension vectors: multiplication adds, addition requires equality, and a coefficient must have `dim==(0,0,0)` before it may multiply $qA$.
3. **Conversion-oracle layer.** Fixed, reviewed conversion constants tested once: $1\ {\rm km/h}=1/3.6\ {\rm m/s}$, $1\ {\rm mph}=0.44704\ {\rm m/s}$ (exact), $1\ {\rm slug/ft^3}=515.378818\ {\rm kg/m^3}$, $1\ {\rm lbf}=4.4482216152605\ {\rm N}$ (exact), $1\ {\rm inHg}=3386.389\ {\rm Pa}$. Any Imperial input is converted at the boundary and thereafter indistinguishable from SI input.

Dimensional audit of the full chain:

$$
\underbrace{\tfrac12\rho V^2}_{{\rm Pa}}
\cdot
\underbrace{A_{\rm ref}}_{{\rm m^2}}
\cdot
\underbrace{C_F}_{1}
=
\underbrace{F}_{{\rm N}}\;\checkmark
\qquad
\frac{\rho V L_c}{\mu}=1\;\checkmark
\qquad
\frac{L}{D}=\frac{{\rm N}}{{\rm N}}=1\;\checkmark
$$

# 2. Technical justification

## 2.1 Pressure and force integration

**[Known physics]** The aerodynamic force on a closed surface $S$ with outward unit normal $\hat{\mathbf n}$ is

$$
\mathbf F
=\oint_S \Big[-p\,\hat{\mathbf n}+\boldsymbol{\tau}_w\Big]\,dA,
\qquad
C_p=\frac{p-p_\infty}{q_\infty},
\qquad
\mathbf C_F=\frac{\mathbf F}{q_\infty A_{\rm ref}} .
$$

Neglecting skin friction (pressure-only integration, a **[Modeling choice]** that underpredicts drag, badly so at low $\alpha$):

$$
C_{F,i}\;\approx\;-\frac{1}{A_{\rm ref}}\oint_S C_p\, n_i\, dA,
\qquad
F_i\approx -\sum_{k} p_k\, n_{i,k}\, A_k
\ \ \text{(discrete panels }k\text{)} .
$$

Justifications and checks:

- For uniform pressure $p=p_\infty$ over a *closed* body, $\oint \hat{\mathbf n}\,dA=\mathbf 0$, so $\mathbf F=\mathbf 0$. This is an exact oracle (T-10) that catches missing panels, flipped normals, and open-surface leaks.
- Only pressure *differences* matter for a closed body: replacing $p$ by $p-p_\infty$ must leave $\mathbf F$ unchanged (T-11).
- Panel-area weighting must satisfy $\sum_k A_k = A_{\rm total}$ and $\sum_k \hat{\mathbf n}_k A_k=\mathbf 0$ for a closed mesh; assert both before trusting any integrated force.

## 2.2 Uncertainty propagation for $F=qAC$

**[Known physics]** With $F=\tfrac12\rho V^{2}AC$, logarithmic differentiation gives exact sensitivity coefficients:

$$
\ln F=\ln\tfrac12+\ln\rho+2\ln V+\ln A+\ln C
\;\;\Rightarrow\;\;
\mathbf s=\nabla_{\ln\mathbf x}\ln F=(1,\;2,\;1,\;1)
\ \text{for}\ \mathbf x=(\rho,V,A,C).
$$

**Uncorrelated inputs (first-order / GUM):**

$$
\boxed{\;
\left(\frac{\sigma_F}{F}\right)^{2}
=
\left(\frac{\sigma_\rho}{\rho}\right)^{2}
+4\left(\frac{\sigma_V}{V}\right)^{2}
+\left(\frac{\sigma_A}{A}\right)^{2}
+\left(\frac{\sigma_C}{C}\right)^{2}\;}
$$

Equivalently via $q$: $\left(\sigma_q/q\right)^2=\left(\sigma_\rho/\rho\right)^2+4\left(\sigma_V/V\right)^2$, then add $A$ and $C$ terms. The two routes must agree — a cross-check oracle.

**Correlated inputs (general law).** With covariance matrix $\boldsymbol\Sigma$ of $(\ln\rho,\ln V,\ln A,\ln C)$,

$$
\operatorname{Var}(\ln F)=\mathbf s^{\!\top}\boldsymbol\Sigma\,\mathbf s,
\qquad
\sigma_F^{2}=\mathbf J\,\boldsymbol\Sigma_{\mathbf x}\,\mathbf J^{\!\top},
\quad
\mathbf J=\Big(\frac{F}{\rho},\,\frac{2F}{V},\,\frac{F}{A},\,\frac{F}{C}\Big).
$$

Correlation arises physically: e.g. $\rho$ computed from the same pressure/temperature sensors that set the tunnel speed controller; $C$ itself derived from a balance force divided by $qA$, making $C$ *anti*-correlated with $q$ — propagating $q$ and $C$ as independent then double-counts. **Rule:** propagate from the *primary measured* quantities (balance force, $p$, $T$, speed setting), not from derived coefficient + derived $q$ pairs that share inputs.

**Validity limits.** First-order propagation assumes small relative errors ($\lesssim 10\%$) and approximate symmetry. $F$ is a product of positive quantities, so its distribution is right-skewed (approximately lognormal for independent lognormal inputs): report median and asymmetric intervals when relative $\sigma>10\%$, and never let a Gaussian interval for $\rho$, $V$, $A$, or $C$ cross zero — sample them as lognormal/truncated, not normal, in Monte Carlo.

## 2.3 Analytical versus Monte Carlo uncertainty

| Aspect | Analytical (first-order) | Monte Carlo |
|---|---|---|
| Cost | closed form | $N\ge10^{5}$ samples for stable 95% tails |
| Correlations | exact via $\boldsymbol\Sigma$ | via Cholesky of $\boldsymbol\Sigma$ or copula |
| Nonlinearity / skew | ignored | captured |
| Domain violations ($\rho\le0$ draws) | n/a | must use positive distributions |
| Standard error of $\hat\sigma_F$ | — | $\approx \sigma_F/\sqrt{2N}$; of a 95% quantile $\approx \sqrt{p(1-p)/N}\,/\,f(x_p)$ |

**[Proposed test]** Acceptance: Monte Carlo $\hat\sigma_F$ and the analytical $\sigma_F$ must agree within $3\,\sigma_F/\sqrt{2N}$ (for $N=10^{6}$, $\approx0.21\%$ of $\sigma_F$). Systematic disagreement beyond that band indicates either large-error nonlinearity (expected, document it) or a defect (investigate). Use a fixed seed and report it; an uncertainty result that is not reproducible is not a result.

## 2.4 Wind-tunnel blockage, wall interference, and scale caveats

**[Modeling choice — parameterized, calibration-required].** Model total blockage as a velocity increment at the model:

$$
\varepsilon=\varepsilon_{\rm solid}+\varepsilon_{\rm wake},
\qquad
V_c=V_u(1+\varepsilon),
\qquad
q_c=q_u(1+\varepsilon)^{2}\approx q_u(1+2\varepsilon),
$$

$$
C_{(\cdot),c}=C_{(\cdot),u}\,\frac{q_u}{q_c}\cdot\frac{1}{(1+\varepsilon)^{2}}
\ \text{(same measured force)},\qquad
\varepsilon_{\rm wake}\approx \frac{A_{\rm ref}}{4A_{\rm tunnel}}\,C_{D,u}
\ \text{(order-of-magnitude form only).}
$$

Solid blockage scales with model volume relative to test-section volume, $\varepsilon_{\rm solid}\sim \tau\lambda\,\mathcal V/A_{\rm tunnel}^{3/2}$, with tunnel-specific constants $\tau,\lambda$. **These constants are not universal physics.** Therefore:

- Report uncorrected *and* corrected values, with $\varepsilon$ and its source (calibration, empty-tunnel survey, or assumed).
- Treat $\varepsilon$ itself as an uncertain input: $\sigma_\varepsilon$ propagates into $q_c$ with sensitivity $2\sigma_\varepsilon/(1+\varepsilon)$.
- Wall interference also changes effective $\alpha$ and streamline curvature (upwash/lift interference) — a $q$-only correction does not fix an $\alpha$ bias. State whether an $\alpha$ correction was applied.

**Rules of thumb [Modeling choice, screening only]:** frontal-area blockage $A_{\rm model,front}/A_{\rm tunnel}>5\%$ requires correction; $>10\%$ requires correction *and* validation against a second model size or CFD. These thresholds screen risk; they do not certify accuracy.

**Scale/Reynolds caveats [Known physics + Modeling choice]:**

- Match $Re_{L_c}$ or correct for it: boundary-layer state, separation, and $C_{D,\min}$ are $Re$-dependent, strongly so for $Re<5\times10^{5}$ (laminar separation bubbles) and across transition.
- If tunnel $Re\ne$ full-scale $Re$, do not transfer $C_D$ (especially friction/form components) without a stated correction or sensitivity band; $C_L$ slope is comparatively $Re$-insensitive below stall, stall angle and $C_{L,\max}$ are not.
- Also state: Mach (incompressible coefficient use is a modeling choice, defensible only for $M\lesssim0.3$), surface roughness and trip/transition fixing, turbulence intensity, model mounting (sting/strut tare and interference), and balance calibration range. An uncorrected support tare invalidates absolute $C_D$ at the few-count level ($0.0001$ in $C_D$), which matters precisely where $L/D$ is quoted.

# 3. Proposed implementation

No code is written here; the following interfaces and test harness are the deliverable specification.

## 3.1 Interfaces

```
Quantity:
  value : float (finite)
  dim   : (M:int, L:int, T:int)          # e.g. Pa = (1,-1,-2), N = (1,1,-2)
  unit  : str                            # label only; value always SI-canonical

  add/sub : require dim equal            -> Quantity(dim same)
  mul/div : dim vectors add/subtract     -> Quantity
  to_dimensionless() : require dim==(0,0,0)

Inputs (all boundary-converted to SI before entry):
  AeroInputs:
    rho_kg_m3   : float > 0
    V_m_s       : float >= 0              # magnitude
    Aref_m2     : float > 0
    Lc_m        : float > 0               # required iff Re requested
    mu_Pa_s     : float > 0               # required iff Re requested
    CL, CD      : float | MISSING         # MISSING is a distinct state, not 0/None-as-0
    alpha_deg   : float in [-180, 180]    # required iff body-axis transform requested

Outputs:
  AeroResult:
    q_Pa, L_N, D_N, Fdown_N : float
    L_over_D : float | UNDEFINED          # UNDEFINED when CD <= 0 or q == 0 (from forces)
    Re       : float | NOT_REQUESTED
    status   : OK | ZERO_SPEED | DOMAIN_ERROR | MISSING_COEFFICIENT | NONFINITE
    uncertainties (optional): sigma_F_N, method: ANALYTICAL|MONTE_CARLO, N_samples, seed

UncertaintyInputs:
    sigma_rho, sigma_V, sigma_A, sigma_C : float >= 0   (absolute, SI)
    corr : 4x4 correlation matrix | None  (None == identity; validate PSD, diag == 1)
```

## 3.2 Computational rules

1. **Validate before arithmetic**, in this order: finiteness (`isfinite` on every input) → domain ($\rho>0$, $A>0$, $L_c>0$, $\mu>0$, $V\ge0$) → coefficient presence → compute.
2. **Guard overflow before squaring:** if $V>\sqrt{{\rm DBL\_MAX}/\max(\rho,\text{tiny})}$ the product overflows float64; since this occurs at $V\gtrsim10^{154}\,$m/s — far outside any physical domain — return `NONFINITE`/domain error by policy rather than emitting `inf`. Compute $q$ as `0.5 * rho * (V*V)` only after the guard; equivalently scale: $q=\tfrac12\rho V\cdot V$ with intermediate finiteness checks.
3. **Zero speed is a valid state, not an error:** $V=0\Rightarrow q=0,\ L=D=0,\ Re=0$, `status=ZERO_SPEED`, and $L/D$=`UNDEFINED` if derived from forces; $L/D=C_L/C_D$ from coefficients remains defined if $C_D>0$ — the interface must state which definition is returned. Recommended: coefficient-based, with the provenance recorded.
4. **Back-calculation** $C_F=F/(qA)$ at $q=0$ or $A\le0$ returns `UNDEFINED`/`DOMAIN_ERROR`, never `0` or `inf`.
5. **High-speed guard [Modeling choice]:** compute $M=V/a$ when a speed of sound is supplied; if $M>0.3$, still return the (definitionally valid) $q$, but attach `COMPRESSIBILITY_CAUTION` because incompressible $C_p$/Bernoulli reasoning and constant-$\rho$ coefficient use are no longer justified. No silent clamping of $V$, $\rho$, or coefficients anywhere.
6. **Angle handling:** accept degrees at the boundary, convert once ($\times\pi/180$), compute in radians; test the $0^\circ$, $90^\circ$ anchors of §2 (body↔wind rotation).

## 3.3 Test oracle (architecture)

- **Oracle A — closed form:** the vectors of §5, computed by hand/high-precision arithmetic independently of the implementation.
- **Oracle B — identities (property tests):** scaling laws that must hold for *random valid* inputs:
  - $F(2V)=4F(V)$ at fixed $\rho,A,C$ (exact in exact arithmetic; tolerance §5.2);
  - $F\propto\rho$, $F\propto A$, $F\propto C$ linearly;
  - $L/D$ invariant under common rescaling of $q$ and $A$;
  - body↔wind rotation round-trip; uniform-pressure closed-body force $=\mathbf0$;
  - unit-conversion invariance: same physical case entered in km/h, mph, slug/ft³ must yield the SI result within conversion rounding.
- **Oracle C — statistical:** Monte Carlo vs. analytical $\sigma_F$ agreement (§2.3), with fixed seed.
- **Negative tests:** every invalid-domain row of §5.3 must produce the specified status and *no* numeric force (no `NaN` leaking into downstream sums).

## 3.4 Wind-tunnel uncertainty and repeatability test design [Proposed test]

**Design.** For a chosen configuration: $n\ge10$ repeat runs at each of $\ge5$ $\alpha$ points spanning the operating range, run order randomized, including (a) repeat runs *without* remounting (repeatability) and (b) runs after full model removal/remount (reproducibility), plus $\alpha$ up-sweep and down-sweep (hysteresis), on $\ge2$ different days (drift).

**Metrics and acceptance (to be fixed before testing):**

- Per-point mean $\bar C_L,\bar C_D$, sample s.d. $s$, coefficient of variation; $s_{C_D}$ reported in drag counts.
- Repeatability limit $r=2.8\,s_{\rm within}$ (approx. 95% limit for the difference of two repeats, ISO-5725-style); remount reproducibility $R=2.8\,s_{\rm total}$ with variance components (within-run, remount, day) from a one-way random-effects ANOVA.
- Hysteresis: $\max_\alpha |C_{(\cdot),\uparrow}-C_{(\cdot),\downarrow}|$ vs. $r$; exceedance triggers a flow-attachment investigation, not data deletion.
- Uncertainty budget table per point: balance, $q$ (via $\rho,V$), $\alpha$ setting, blockage $\varepsilon$, tare — combined by §2.2 from *primary* measurements; expanded uncertainty $U=k\,u_c$, $k=2$.
- Control: a check-standard configuration run each day; plot on a control chart; a shift $>U$ invalidates that day’s batch pending investigation.

# 4. Identified limitations

1. **Coefficient provenance.** All formulas verify arithmetic, not aerodynamics: $C_L,C_D$ from CFD, tunnel, or tables carry their own $Re$, Mach, roughness, and geometry dependence. This verification cannot detect a *wrong but dimensionally consistent* coefficient.
2. **Incompressible framing.** $q=\tfrac12\rho V^2$ is a definition, but using constant $\rho$ and incompressible pressure coefficients fails progressively for $M\gtrsim0.3$; compressible dynamic pressure and $C_p$ corrections are out of scope and must be handled by a separate, explicitly invoked model.
3. **Steady, uniform freestream assumed.** Gusts, yaw ($\beta\ne0$), unsteady $\dot\alpha$, and rotational effects require side-force/moment coefficients ($C_Y,C_l,C_m,C_n$) and are not covered by the 2-D $C_L,C_D$ chain. The body↔wind rotation given is planar only.
4. **First-order uncertainty** is a small-error, near-Gaussian approximation; for relative $\sigma\gtrsim10\%$, skewed inputs, or quantities near a domain boundary ($C_D\to0$ in $L/D$, whose uncertainty diverges as $C_L\sigma_{C_D}/C_D^{2}$), Monte Carlo with physically bounded distributions is required, and $L/D$ uncertainty may be so large that quoting $L/D$ at all is misleading.
5. **Blockage/wall corrections** are parameterized placeholders until calibrated for a specific tunnel, model, and mounting. Applying the order-of-magnitude wake-blockage form as if exact can easily introduce errors comparable to the correction itself (typically a few percent in $q$).
6. **Pressure integration** neglecting viscous stress underpredicts drag; panel integration is additionally sensitive to mesh resolution at suction peaks and trailing edges, surface leaks, and normal orientation. The zero-net-force oracle detects leaks but not under-resolution.
7. **Reference-area ambiguity.** $C_L$ on wing area vs. $C_D$ on frontal area (common in automotive practice) breaks the $L/D=C_L/C_D$ identity and any force sum that assumes a shared $A_{\rm ref}$. The interface mitigates but cannot eliminate mislabeled external data.
8. **Float64 domain.** Results are verified for physically sane ranges ($\rho$: $10^{-3}$–$10^{4}$ kg/m³, $V$: $0$–$10^{3}$ m/s). Outside these, outputs may remain finite while being physically meaningless; the overflow guard prevents `inf`, it does not confer validity.
9. **No experimental validation is performed here.** The wind-tunnel design in §3.4 is a protocol; no tunnel data were available to this verification, so repeatability figures are acceptance criteria, not results.

# 5. Verification evidence

All expected values below were computed independently of any implementation (hand/high-precision arithmetic from the stated inputs). “Exact” values are exact in decimal or rational arithmetic; an implementation in float64 must match within §5.2 tolerances.

## 5.1 Numeric test vectors

| ID | Inputs (SI) | Expected output | Derivation |
|---|---|---|---|
| T-1 | $\rho=1.225,\ V=10$ | $q=61.25$ Pa **(exact)** | $\tfrac12(1.225)(10^2)=0.6125\times100$ |
| T-2 | T-1 $+\ A=0.5,\ C_L=1.2,\ C_D=0.06$ | $L=36.75$ N, $D=1.8375$ N **(exact)**, $L/D=20$ **(exact)** | $61.25\times0.5\times1.2$; $61.25\times0.5\times0.06$; $1.2/0.06$ |
| T-3 | $\rho=1.225,\ V=20,\ A=2,\ C_L=0.8,\ C_D=0.05$ | $q=245$ Pa, $L=392$ N, $D=24.5$ N **(exact)**, $L/D=16$ **(exact)** | $\tfrac12(1.225)(400)=245$; $245\times2\times0.8$, etc. |
| T-4 (downforce) | $\rho=1.225,\ V=30,\ A=1.5,\ C_L=-2.0$ | $q=551.25$ Pa, $L=-1239.1875$ N, $F_{\rm down}=+1239.1875$ N | $\tfrac12(1.225)(900)=551.25$; $551.25\times1.5\times(-2)$; sign flips per §1.2 |
| T-5 (Re) | $\rho=1.225,\ V=10,\ L_c=1,\ \mu=1.8\times10^{-5}$ | $\nu=1.4693877551020407\times10^{-5}$ m²/s, $Re=680\,555.\overline5$ | $\nu=\mu/\rho$; $Re=12.25/(1.8\times10^{-5})=680555.55\ldots$ |
| T-6 (scaling identity) | any T-2 input with $V\to2V$ | $q,L,D\times4$; $L/D$ unchanged; $Re\times2$ | $F\propto V^2$, $Re\propto V$ |
| T-7 (unit oracle) | T-1 entered as $V=36$ km/h; $\rho=0.0023769$ slug/ft³ $\to1.225$ kg/m³ (4 s.f.) | $q=61.25$ Pa (within conv. rounding, §5.2) | $36/3.6=10$ m/s exactly |
| T-8 (uncertainty, uncorrelated) | T-2 force $F=36.75$ N; rel. $\sigma$: $\rho$ 1%, $V$ 2%, $A$ 1%, $C$ 5% | $(\sigma_F/F)=\sqrt{0.01^2+4(0.02)^2+0.01^2+0.05^2}=\sqrt{0.0043}=0.0655744$ → $\sigma_F=2.40985$ N (≈2.410 N) | §2.2 boxed formula |
| T-9 (uncertainty, correlated) | T-8 $+$ corr$(\ln\rho,\ln V)=+0.5$ | Var $=0.0043+2(1)(2)(0.5)(0.01)(0.02)=0.0047$; $\sigma_F/F=0.0685565$ → $\sigma_F=2.51945$ N (≈2.519 N) | $\mathbf s^{\!\top}\boldsymbol\Sigma\mathbf s$; correlation *increases* $\sigma_F$ here (ρ,V positively aligned through $V^2$) |
| T-10 (axis rotation) | $C_N=1.0,\ C_A=0.10,\ \alpha=10^\circ$ | $C_L=\cos10^\circ-0.1\sin10^\circ=0.967450$, $C_D=\sin10^\circ+0.1\cos10^\circ=0.272129$ (6 s.f.); round-trip returns $(1.0,0.10)$ | $\cos10^\circ=0.98480775$, $\sin10^\circ=0.17364818$ |
| T-11 (pressure integration) | closed unit cube, uniform $p-p_\infty=100$ Pa on all faces | $\mathbf F=\mathbf 0$ exactly (each component) | $\oint\hat{\mathbf n}\,dA=0$ |
| T-12 (pressure integration) | flat plate, $A=2$ m², $\Delta p=p_{\rm lower}-p_{\rm upper}=50$ Pa, normal vertical | $|F|=100$ N; equivalent $C_F=100/(qA)$: at $q=61.25$ Pa, $C_F=0.816327$ (6 s.f.) | $F=\Delta p\,A$; $100/122.5$ |
| T-13 (Monte Carlo) | T-8 distributions, lognormal inputs, $N=10^{6}$, fixed seed | $\hat\sigma_F$ within $3\sigma_F/\sqrt{2N}\approx0.00511$ N of $2.40985$ N (i.e. rel. agreement $\approx0.21\%$); median $< $ mean (right skew) | §2.3 |

## 5.2 Tolerance rationale

- **Closed-form float64 results (T-1…T-6, T-10…T-12):** relative tolerance $10^{-12}$. Float64 machine epsilon is $2.22\times10^{-16}$; a handful of multiplications accumulates $\lesssim10^{-14}$ relative error, so $10^{-12}$ is tight enough to catch unit, factor-of-2 ($\tfrac12$ omission changes $q$ by $2\times$, i.e. $100\%$), and area-reference defects, while never failing on rounding. Absolute floor: $10^{-12}\times$ scale of the quantity, to handle near-zero results.
- **Exact-decimal vectors** (T-1, T-2, T-3): these are exactly representable or near-exact decimals; an implementation failing at $10^{-12}$ relative has a real defect (e.g. $g=9.81$ mixed into a force, km/h not converted).
- **Conversions (T-7):** tolerance set by the input’s stated precision — 4-significant-figure slug/ft³ input ⇒ relative tolerance $5\times10^{-4}$; exact conversions (km/h, mph, lbf) inherit the $10^{-12}$ rule.
- **Statistical (T-13):** tolerance derived from Monte Carlo standard error, not chosen ad hoc: $3\sigma/\sqrt{2N}$. Halving the tolerance requires $4\times$ the samples.
- **Integrated forces from meshes:** tolerance must scale with quadrature/mesh error; require a mesh-refinement pair (force change on doubling resolution $<$ stated tolerance, suggested $10^{-3}$ relative for engineering use) rather than a single absolute number.

## 5.3 Invalid-domain and non-finite cases

| Case | Required behavior |
|---|---|
| $V=0$ (valid) | $q=L=D=Re=0$, `status=ZERO_SPEED`; $L/D$ from forces = `UNDEFINED`; no division by $q$ anywhere |
| $V<0$ as a *signed component* input where a magnitude is required | `DOMAIN_ERROR` (caller must pass $|\mathbf V|$); never silently take $|V|$ or $V^2$ and hide a frame error — note $V^2$ alone would mask it, which is precisely why validation precedes squaring |
| $V=\,$NaN or $\pm\infty$; any NaN/$\infty$ input | `NONFINITE`, no numeric outputs; NaN must not propagate into sums, means, or Monte Carlo statistics |
| $\rho=0$ or $\rho<0$ | `DOMAIN_ERROR` ($\rho=0$ is vacuum: a separate explicit model, not a silent $F=0$) |
| $A_{\rm ref}\le0$ | `DOMAIN_ERROR` |
| $L_c\le0$ or $\mu\le0$ (Re requested) | `DOMAIN_ERROR` for the Re output only; force outputs unaffected |
| $C_L$ or $C_D$ missing | `MISSING_COEFFICIENT` for the affected force only; the other force still computed. Missing $\ne$ 0 |
| $C_D=0$, $L/D$ requested | `UNDEFINED` (state whether from coefficients or forces) |
| $C_D<0$ | compute if requested but attach sign-warning status (thrust/axis error per §1.2) |
| Very large $V$ (e.g. $10^{200}$ m/s) | overflow guard trips → `NONFINITE`/domain error; output must never be `inf` or a wrapped negative |
| Very small $V$ (e.g. $10^{-200}$ m/s) | $V^2$ underflows to 0 in float64 → $q=0$ with `ZERO_SPEED`-like underflow note; acceptable only if flagged, since $Re$ and forces are then 0 by underflow, not physics |
| Correlation matrix not PSD, diagonal $\ne1$, or $\sigma<0$ | reject uncertainty request with validation error; do not “repair” silently |
| Monte Carlo draw producing $\rho\le0$ (Gaussian input dist.) | indicates wrong distribution choice (§2.2): use lognormal/truncated; count and report rejected draws if truncation is used |

## 5.4 What this evidence does and does not establish

The vectors in §5.1 establish **arithmetic, dimensional, sign-convention, and statistical correctness** of the calculation chain against independent hand computation. They do not establish that any particular $C_L,C_D$ dataset is aerodynamically correct for a given geometry, $Re$, or Mach — that requires the wind-tunnel protocol of §3.4 (or flight/CFD cross-validation) executed with its pre-registered acceptance limits.
