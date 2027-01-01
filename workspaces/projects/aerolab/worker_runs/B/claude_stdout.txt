# 1. Findings

**Chosen Level 2 method: D2Q9 lattice Boltzmann (BGK), not a panel/vortex method.**

- **D2Q9 LBM — chosen.** It discretizes the (weakly-compressible) Navier–Stokes equations on a Cartesian grid: streaming is exact shift operations (`np.roll`), collision is local algebra, so it vectorizes fully in NumPy and runs experiment-scale cases (e.g. 400×200×9 ≈ 720k distribution values) in seconds. Viscosity, unsteady wakes, and qualitative separation emerge from the method; drag is non-zero and computable. Arbitrary 2D silhouettes (airfoil, cylinder, vehicle-like bluff profile) are just a boolean mask — no surface meshing.
- **Panel/vortex potential flow — rejected as the core, retained only as a cross-check.** It solves inviscid, irrotational Laplace flow: no boundary layer, no separation, and steady drag ≡ 0 (d'Alembert's paradox) without ad-hoc corrections. It also needs a clean paneled geometry, a dense influence-matrix solve, and a Kutta condition. Its failure mode is worse for an educational tool: it silently returns plausible-looking but physically wrong drag. It remains useful only as a thin-airfoil lift-slope sanity check, $C_l \approx 2\pi\alpha$ (known thin-airfoil result).
- **Scope finding:** Level 2 must be labeled a simplified 2D simulation, never full vehicle CFD: 2D, laminar, low-Re, no turbulence model, no 3D/ground/wheels. Every result object carries `fidelity="level2_simplified_2d_lbm_not_vehicle_cfd"`.
- **Level 3 finding:** OpenFOAM is currently unavailable on this machine. The adapter therefore defaults to case generation + validation with explicit status `UNAVAILABLE`, and invokes an executable only when one is genuinely found — it never fabricates numbers.
- **Exploration caveat:** in this session sub-agent/shell dispatch was unavailable, so no existing AEROLAB files were verified; the implementation step 0 (below) is a re-check of the repo layout before any file is created, reusing any existing status/result/config types found instead of duplicating them.

# 2. Technical justification

**Known physics** (established results, not choices): low-Mach incompressible Navier–Stokes behavior recovered by D2Q9 via Chapman–Enskog expansion; no-slip walls; vortex-shedding onset for a cylinder at Re ≳ 47; momentum-deficit/force equivalence. **Modeling choices** (must be disclosed in outputs): BGK single-relaxation collision, artificial compressibility with $c_s^2 = 1/3$, half-way bounce-back staircase boundaries, equilibrium inlet / zero-gradient outlet, periodic top/bottom.

**Governing discretized equations** (lattice units $\Delta x=\Delta t=1$). Velocities: $e_0=(0,0)$, $e_{1..4}=(\pm1,0),(0,\pm1)$, $e_{5..8}=(\pm1,\pm1)$; weights $w_0=4/9$, $w_{1..4}=1/9$, $w_{5..8}=1/36$.

$$\rho=\sum_i f_i,\qquad \rho\mathbf{u}=\sum_i f_i\mathbf{e}_i,\qquad f_i^{eq}=w_i\rho\left[1+\frac{\mathbf{e}_i\!\cdot\!\mathbf{u}}{c_s^2}+\frac{(\mathbf{e}_i\!\cdot\!\mathbf{u})^2}{2c_s^4}-\frac{u^2}{2c_s^2}\right]$$

$$f_i(\mathbf{x}+\mathbf{e}_i,t+1)=f_i(\mathbf{x},t)-\tfrac{1}{\tau}\left[f_i-f_i^{eq}\right],\qquad \nu=c_s^2(\tau-\tfrac12)=\tfrac{\tau-0.5}{3},\qquad p=c_s^2\rho=\rho/3$$

**Stability gates (checked before stepping, violations = explicit config error, never silent clamping):**
1. $\tau \ge 0.55$ practical floor ($\tau>0.5$ is the hard BGK stability limit; $\nu_{lu}\ge 0.0167$).
2. Mach: $Ma = U_{lu}\sqrt{3} \le 0.15 \Rightarrow U_{lu}\le 0.086$; default $U_{lu}=0.05$ ($Ma\approx0.087$, compressibility error $O(Ma^2)\approx0.75\%$).
3. Re coupling: $\nu_{lu}=U_{lu}L_{lu}/Re$. Worked feasible point: $L=100$, $U=0.05$, $Re=200 \Rightarrow \nu=0.025,\ \tau=0.575$ ✓. Worked rejected point: $L=80$, $Re=500 \Rightarrow \tau=0.524$ ✗ — validator must demand a finer grid or lower Re.
4. Streaming is CFL ≡ 1 by construction (one node per step); no CFL knob is invented.
5. Divergence watchdog every 100 steps: non-finite $f$, $\rho\notin[0.5,2.0]\rho_0$, or $\max|u|>0.3$ ⇒ stop with status `DIVERGED` and the last finite snapshot.

**Boundary conditions:** west equilibrium (or Zou–He upgrade) velocity inlet with ramp $U(t)=U\min(1,t/200)$; east zero-gradient outlet (`f[:,-1]=f[:,-2]`, ≥6L wake advised); north/south periodic with blockage warning above body-height/domain-height > 0.2; body = half-way bounce-back on a rasterized mask (staircase error $O(\Delta x)$, disclosed; warn if airfoil thickness < ~8 nodes).

**Forces:** momentum exchange over boundary links, $\mathbf{F}=\sum [f_i-f_{\bar i}]\,\mathbf{e}_i$ per unit span; $q_\infty=\tfrac12\rho_0U^2$, $C_D=F_x/(q_\infty L_{ref})$, $C_L=F_y/(q_\infty L_{ref})$, $C_p=(p-p_\infty)/q_\infty$. Reported only as trailing-window mean ± std after convergence checks; cross-checked against wake momentum-deficit $C_D$ (agreement target ~15% at Re=100 — a proposed test, §5).

**Convergence checks:** `CONVERGED_STEADY` only if trailing-500-step drift of mean $C_D,C_L$ each < 1e-3 and $\|\mathbf{u}-\mathbf{u}_{prev}\|_\infty/U<10^{-5}$; if instead $C_L(t)$ is cleanly periodic, report `UNSTEADY_PERIODIC` with Strouhal $St=f_{shed}D/U$ from FFT; hard caps `max_steps=20000` / `timeout_s=120` ⇒ `MAX_STEPS`/`TIMEOUT` with unconverged labeling. Physical time exists only via a caller-supplied unit mapping, $\Delta t_{phys}=\Delta x_{phys}U_{lu}/u_{phys}$; otherwise steps are reported, not seconds.

# 3. Proposed implementation

**Level 2 — `level2_lbm.py`** (path adjusted to repo layout in step 0):

```python
class RunStatus(str, Enum):
    CONVERGED_STEADY="converged_steady"; UNSTEADY_PERIODIC="unsteady_periodic"
    MAX_STEPS="max_steps_reached"; DIVERGED="diverged"; TIMEOUT="timeout"
    INVALID_CONFIG="invalid_config"

@dataclass(frozen=True)
class LBMConfig:
    nx:int=400; ny:int=200; u_inlet:float=0.05; reynolds:float=200.0
    char_length:float=100.0; max_steps:int=20_000; timeout_s:float=120.0
    check_every:int=100; ramp_steps:int=200
    solid_mask: np.ndarray|None=None   # bool[ny,nx]
    # __post_init__ derives nu, tau and enforces gates of section 2

@dataclass
class LBMResult:
    status: RunStatus
    u: np.ndarray; v: np.ndarray; rho: np.ndarray; pressure: np.ndarray
    cl_series: np.ndarray; cd_series: np.ndarray
    cl_mean: float|None; cl_std: float|None
    cd_mean: float|None; cd_std: float|None; strouhal: float|None
    steps_completed: int
    fidelity: str = "level2_simplified_2d_lbm_not_vehicle_cfd"
    warnings: list[str] = ...; message: str = ""

def run_lbm(cfg: LBMConfig) -> LBMResult: ...
def cylinder_mask(ny, nx, cx, cy, diameter_lu) -> np.ndarray: ...
def airfoil_mask(ny, nx, cx, cy, chord_lu, thickness=0.12, aoa_deg=0.0) -> np.ndarray: ...
    # NACA 00xx: yt = 5*t*c*(0.2969*sqrt(x/c)-0.1260*(x/c)-0.3516*(x/c)^2
    #                         +0.2843*(x/c)^3-0.1036*(x/c)^4)
```

Core loop (pseudocode): `f=feq(ρ0,U)` → per step: moments → inlet/outlet macroscopic BCs → `feq` → collide `f -= (f-feq)/tau` → stream via `np.roll` → half-way bounce-back → momentum-exchange forces → every 100 steps: watchdog + `time.monotonic()` deadline + convergence window. Divergence/timeout safety: both return the last *finite* field snapshot (rolling copy); `np.nan_to_num` masking is forbidden — non-finite means `DIVERGED`, never a cleaned-up "result". Grid memory gate before allocation ($n_x n_y \cdot 9 \cdot 8$ bytes ≤ ~500 MB). SciPy is used only for helpers (FFT, point-in-polygon); the time loop is pure NumPy.

**Level 3 — `level3_openfoam.py`:**

```python
class FoamStatus(str, Enum):
    UNAVAILABLE="unavailable"      # no executable found — the current machine
    CASE_GENERATED="case_generated" # written + validated, not run
    FAILED="failed"; TIMEOUT="timeout"
    COMPLETED="completed"          # exit 0 AND log/residual checks pass

def find_openfoam() -> str|None: ...        # shutil.which("simpleFoam") etc.
def write_case(spec: FoamCaseSpec) -> list[Path]: ...
    # only inside spec.case_dir: system/{controlDict,fvSchemes,fvSolution},
    # constant/transportProperties, 0/{U,p}, blockMeshDict; deterministic text
def validate_case(case_dir) -> list[str]: ...
    # no binary needed: files exist, braces balanced, required keys present,
    # no unresolved placeholders; [] means structurally valid
def run_case(spec, timeout_s=600.0, execute=False) -> FoamResult: ...
```

`run_case` logic: `execute=False` ⇒ validate ⇒ `CASE_GENERATED`/`FAILED`; executable missing ⇒ `UNAVAILABLE` before any subprocess (no numeric fields exist on `FoamResult` unless parsed from a real completed run); otherwise `subprocess.run([exe,"-case",dir], shell=False, timeout=...)` — `TimeoutExpired` ⇒ `TIMEOUT`, non-zero ⇒ `FAILED` with log tail, zero ⇒ `COMPLETED` only after log scan (e.g. `End`, residual sanity), else `FAILED`. Case dirs are sandboxed under the project; `..`/outside paths refused.

**Steps:** 0) re-explore repo and reuse existing types; 1) Level 2 module + gates; 2) Level 2 tests; 3) Level 3 module; 4) Level 3 tests (all pass without OpenFOAM); 5) docs section carrying §4 verbatim. Full plan written to `/home/nabil/.claude/plans/workspace-facts-current-workspace-happy-starlight.md`.

# 4. Identified limitations

- **Not vehicle CFD and not full CFD:** 2D, laminar, validated-envelope target Re ≈ 40–500, weakly compressible; no turbulence modeling (plain BGK is not LES/DNS), no 3D wake, ground effect, wheels, or thermal effects. Vehicle-shaped masks yield qualitative pictures only; quoting absolute vehicle $C_D$ from Level 2 as engineering data is prohibited.
- Staircase bounce-back geometry error $O(\Delta x)$; thin airfoils (< ~8 nodes thick) unreliable — warned, not fixed.
- Equilibrium inlet / zero-gradient outlet are approximations; short wakes (< 6L) contaminate $C_D$.
- The $\tau\ge0.55$ gate intrinsically caps attainable Re at fixed resolution (§2) — disclosed in every `INVALID_CONFIG` message.
- Periodic top/bottom causes blockage artifacts above ratio 0.2 (warned).
- Pressure is gauge $\Delta p$ from an artificial equation of state unless a unit mapping is supplied; $C_p$ is the preferred comparable output.
- Level 3 today is generation/validation only (`UNAVAILABLE`). Where OpenFOAM exists, `validate_case` checks file structure/keys — not mesh quality, $y^+$, turbulence-model choice, or physics correctness; `COMPLETED` means "solver exited cleanly and log checks passed", not "results are correct".
- No number in this report is a measured result: values are defining formulas, config gates, or acceptance thresholds for future tests. Nothing is fabricated.

# 5. Verification evidence

No code was executed in this read-only planning session, so the evidence below is specified with pass criteria fixed in advance — each item is a test to implement and run, and any number later quoted in docs must trace to one of these artifacts or be removed:

**Level 2 unit tests:** (1) `feq` reproduces $\rho,\rho\mathbf{u}$ to < 1e-12 and collision conserves mass/momentum per node to < 1e-12; (2) gates reject $\tau<0.55$ (L=80, Re=500 case), $U=0.2$, and oversized grids pre-allocation; (3) Poiseuille channel centerline velocity within 2% of the analytic parabola at $\tau=0.8$ (validates $\nu=(\tau-\tfrac12)/3$); (4) empty domain keeps uniform flow to $\|u-U\|_\infty<10^{-10}$ after 500 steps.

**Level 2 validation (literature targets, confirmed only by running):** (5) cylinder Re=100 ⇒ `UNSTEADY_PERIODIC`, $C_D$ mean in [1.2, 1.5], $St$ in [0.14, 0.19] (literature ≈ 1.33–1.4 / 0.164); (6) cylinder Re=40 ⇒ `CONVERGED_STEADY`, $C_D$ in [1.4, 1.7]; (7) grid independence at D = 50/75/100 — quote $C_D$ only if the two finest differ < 2%, else report the spread; (8) divergence drill (forced $\tau=0.51$) ⇒ `DIVERGED` with finite fields and no exception; timeout drill ⇒ `TIMEOUT` with labeled-unconverged partials; (9) performance floor: 200×100 grid, 200 steps < 10 s (a floor to measure against, not a benchmark claim).

**Level 3 tests (must pass with OpenFOAM absent — the current machine):** (10) `find_openfoam()` returns None ⇒ `run_case(execute=True)` returns `UNAVAILABLE`, spawns no process (monkeypatch assertion), exposes no numeric results; (11) `write_case` ⇒ all required files present and `validate_case()==[]`; deleted file / corrupted brace / leftover placeholder each produce a specific problem string and `FAILED`; (12) stub executables on PATH: exit 0 + plausible log ⇒ `COMPLETED`, exit 3 ⇒ `FAILED` with log tail, sleeper past 1 s timeout ⇒ `TIMEOUT` with no orphan process (stubs are fixtures, never presented as OpenFOAM); (13) case-dir path traversal refused.

**End-to-end acceptance:** Re=100 cylinder run + Level 3 generate/validate demo, attaching (a) test output, (b) $C_D/C_L$ time-series summary with status, (c) grid-independence table, (d) the applicable §4 limitations — this bundle, not this plan, is the verification evidence for any claimed result.
