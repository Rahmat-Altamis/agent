from __future__ import annotations

import concurrent.futures
import datetime as dt
import json
import os
from pathlib import Path
import subprocess
import time

PROJECT = Path('/home/nabil/agent/workspaces/projects/aerolab').resolve()
AGENT = Path('/home/nabil/agent').resolve()
assert PROJECT.is_relative_to(AGENT / 'workspaces' / 'projects')
assert PROJECT.name == 'aerolab'

COMMON = f'''
You are one member of the AEROLAB engineering team. This is a concrete deliverable task, not a request for generic opinions.
Exact AEROLAB workspace path: {PROJECT}
Your permitted file scope for this initial task: READ ONLY access to files under {PROJECT}; you must make NO filesystem modifications. Return your complete deliverable in your final message.
Never read, modify, or write files under the agent runtime root {AGENT} outside the exact project path above. Never modify agent source, configuration, orchestrator files, existing virtual environments, or projects outside AEROLAB. Do not install packages, copy credentials, invoke external CFD, or fabricate research citations or experimental results.
You may rely on established engineering principles and clearly label any heuristic model coefficient as an assumption requiring calibration. Do not claim OpenFOAM was run.

Required response structure, with all five headings exactly present:
1. Findings
2. Technical justification
3. Proposed implementation
4. Identified limitations
5. Verification evidence
In Verification evidence, distinguish reasoning/dimensional checks from checks you actually executed. Include specific equations, interface contracts, parameter bounds, test cases, and failure behavior as relevant. Be concise enough to integrate, but technically specific.
'''

tasks = {
    'A_aerodynamics': COMMON + '''
ROLE: Worker A — Aerodynamics Researcher.
Concrete task: Define a physically honest analytical model for an F1-inspired parameterized vehicle supporting front wing angle, rear wing angle, ride height, speed, air density, and an explicitly named ground-effect assumption. Use conventional CL positive upward, downforce positive downward as a separate derived quantity, and CD positive. Establish component-area or coefficient conventions, reference length for Reynolds number, pressure-distribution expectations, boundary-layer/turbulence limitations, and plausible qualitative trade-offs without pretending parameter angles map directly to real F1 parts. Propose a small set of named, documented model parameters and their domains, including a body lift term and component drag contributions. Recommend which variables are valid for an experimental matrix and what Level 1 cannot predict (especially pressure distributions). Give numerical hand-check cases with SI units and signs. Address zero speed and high subsonic Mach warnings.
''',
    'B_cfd': COMMON + '''
ROLE: Worker B — CFD Engineer.
Concrete task: Design a genuinely executable Level 2 simplified numerical model that is tractable in Python/NumPy on CPU and clearly distinct from both Level 1 and full CFD. Strongly evaluate a 2D incompressible potential-flow vortex-panel airfoil calculation near a ground boundary versus alternatives. Specify geometry generation, panel orientation, normal boundary conditions, Kutta condition, linear-system unknowns and matrix dimensions, Cp and velocity recovery, lift integration, drag handling without violating or hiding d'Alembert's paradox, ground mapping from ride-height assumptions, grid convergence and boundary-distance sensitivity, invalid domains, and solver settings. State exactly how results map (and do not map) to a whole vehicle. Include OpenFOAM Level 3 preflight and execution interface behavior when unavailable. Give stability/convergence tests and hand-checks.
''',
    'C_backend': COMMON + '''
ROLE: Worker C — Backend Architect.
Concrete task: Produce an implementable modular backend design using Python, FastAPI, NumPy/SciPy where needed, stdlib sqlite3, Pydantic, and no extra dependencies. Specify package tree and module interfaces for configurations, experiments, variants, simulation runs, async execution, wind tunnel measurements, comparisons, exports, reports, research loops, worker orchestration, and reproducibility. Give SQLite DDL including uniqueness and foreign-key behavior, transaction strategy, immutable snapshots, model version and input/code hashes, status transitions, solver timeout and worker failure handling, duplicate/corrupt record handling, and FastAPI route/error mapping. Define JSON contracts for required run fields and consistency rules. Prefer a simple in-process service layer callable synchronously by tests and asynchronously by FastAPI. Explain reproducibility limits of random wind tunnel measurements and numeric BLAS operations.
''',
    'D_math': COMMON + '''
ROLE: Worker D — Mathematical Verification Engineer.
Concrete task: Independently derive and verify q=1/2*rho*v^2, F=q*A*C, Re=rho*v*L/mu, CL/CD sign conventions, force coefficients, downforce/drag efficiency, Reynolds units, Cp integration units, pressure-to-force integration in a panel method, and wind tunnel uncertainty propagation. Design an explicit unit system (no external package) that verifies dimensions and rejects inconsistent units. Supply numerical test cases including zero speed, density/rho and area scaling, high speed, negative area/rho, NaN/Inf, missing coefficients, non-positive dynamic viscosity, Cp of a known simple distribution, and propagated force uncertainty. Identify common sign and coefficient mistakes in analytical and panel models. Give tolerances and explain why Level 1 coefficient ratios need not equal Level 2 section coefficients.
''',
    'E_adversarial': COMMON + '''
ROLE: Worker E — QA and Adversarial Reviewer (initial phase).
Concrete task: Build a prioritized adversarial test and acceptance matrix for AEROLAB covering every mission condition: zero and extremely high velocity, invalid density, missing coefficients, negative area, inconsistent units, NaN/Inf, numerical instability, solver timeout, incomplete experiments, duplicate IDs, corrupted SQLite JSON/history, worker crash and conflicting recommendations, unavailable Level 3, OpenFOAM timeout/nonzero exit, non-deterministic seed issues, Pareto ranking mistakes, and unsupported engineering conclusions. For each, specify exact input/setup, expected HTTP or service behavior, persistence/status behavior, and evidence that no stale/fabricated result survives. Also challenge likely analytical and panel-model assumptions and propose physically plausible magnitude ranges and red-flag criteria.
''',
    'F_integration_initial': COMMON + '''
ROLE: Worker F — Integration Engineer (initial contract phase).
Concrete task: Propose coherent cross-module interfaces and resolve conflicts among the mission requirements before implementation. Define dataclasses/Pydantic models or typed dict contracts for VehicleConfig, SolverSettings, SimulationRequest, SimulationResult, Engine protocol, Experiment, RunRecord, WindTunnelConfig/Result, and research-loop reports. Reconcile signed CL with positive downforce, Level 1 vs Level 2 vs Level 3 provenance, execution status versus validation status, partial matrix runs, timeouts, async API behavior, worker-generated files outside the package, and model versioning. Specify a conflict-resolution policy for multiple research workers and a deliverable checklist mapping all ten required reports/artifacts to code or documentation. Include concrete integration tests that prove modules actually work together.
''',
}

runs_dir = PROJECT / 'worker_runs' / 'initial'
runs_dir.mkdir(parents=True, exist_ok=True)
tmpdir = PROJECT / '.worker_tmp'
tmpdir.mkdir(exist_ok=True)

def run_one(item):
    name, prompt = item
    wdir = runs_dir / name
    wdir.mkdir(parents=True, exist_ok=True)
    (wdir / 'prompt.md').write_text(prompt, encoding='utf-8')
    final_path = wdir / 'final.md'
    started = dt.datetime.now(dt.timezone.utc).isoformat()
    t0 = time.monotonic()
    attempts = []

    codex = '/home/nabil/.npm-global/bin/codex'
    cmd = [codex, 'exec', '--sandbox', 'read-only', '-C', str(wdir),
           '--skip-git-repo-check', '--ephemeral', '--ignore-user-config',
           '--ignore-rules', '--color', 'never', '--output-last-message',
           str(final_path), '-']
    env = os.environ.copy()
    env['TMPDIR'] = str(tmpdir)
    env['AEROLAB_WORKSPACE'] = str(PROJECT)
    try:
        p = subprocess.run(cmd, input=prompt, text=True, capture_output=True,
                           cwd=str(wdir), env=env, timeout=600)
        (wdir / 'codex.stdout.log').write_text(p.stdout, encoding='utf-8')
        (wdir / 'codex.stderr.log').write_text(p.stderr, encoding='utf-8')
        attempts.append({'engine': 'codex', 'returncode': p.returncode,
                         'stderr_tail': p.stderr[-1000:]})
    except Exception as exc:
        attempts.append({'engine': 'codex', 'exception': repr(exc)})

    valid = final_path.exists() and final_path.stat().st_size > 500
    if not valid:
        claude = '/home/nabil/.local/bin/claude'
        ccmd = [claude, '-p', '--bare', '--tools', '', '--output-format', 'text', prompt]
        try:
            cp = subprocess.run(ccmd, text=True, capture_output=True,
                                cwd=str(wdir), env=env, timeout=600)
            (wdir / 'claude.stdout.log').write_text(cp.stdout, encoding='utf-8')
            (wdir / 'claude.stderr.log').write_text(cp.stderr, encoding='utf-8')
            attempts.append({'engine': 'claude', 'returncode': cp.returncode,
                             'stderr_tail': cp.stderr[-1000:]})
            if cp.returncode == 0 and len(cp.stdout) > 500:
                final_path.write_text(cp.stdout, encoding='utf-8')
                valid = True
        except Exception as exc:
            attempts.append({'engine': 'claude', 'exception': repr(exc)})

    text = final_path.read_text(encoding='utf-8') if final_path.exists() else ''
    required = ['1. Findings', '2. Technical justification',
                '3. Proposed implementation', '4. Identified limitations',
                '5. Verification evidence']
    missing_headings = [h for h in required if h not in text]
    meta = {'worker': name, 'workspace': str(PROJECT), 'permitted_scope': str(wdir),
            'filesystem_policy': 'worker sandbox read-only; orchestrator owns output capture',
            'started_utc': started, 'duration_s': time.monotonic() - t0,
            'attempts': attempts, 'deliverable_present': valid,
            'missing_headings': missing_headings, 'deliverable_chars': len(text)}
    (wdir / 'metadata.json').write_text(json.dumps(meta, indent=2), encoding='utf-8')
    return meta

results = []
with concurrent.futures.ThreadPoolExecutor(max_workers=6) as pool:
    futures = [pool.submit(run_one, item) for item in tasks.items()]
    for f in concurrent.futures.as_completed(futures):
        try:
            r = f.result()
        except Exception as exc:
            r = {'error': repr(exc)}
        results.append(r)
        (runs_dir / 'progress.json').write_text(json.dumps(results, indent=2), encoding='utf-8')
(runs_dir / 'summary.json').write_text(json.dumps(results, indent=2), encoding='utf-8')
print(json.dumps({'completed': len(results), 'deliverables': sum(1 for r in results if r.get('deliverable_present')), 'summary': str(runs_dir / 'summary.json')}))