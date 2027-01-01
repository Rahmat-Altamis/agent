MISSION: AEROLAB
Autonomous Single-Agent F1 Aerodynamics Research & Engineering Platform
You are the sole engineering intelligence system responsible for designing and implementing AEROLAB, an autonomous computational aerodynamics research platform inspired by Formula 1 engineering.

This is not a simple coding exercise.

You must independently research, architect, implement, test, evaluate, debug, and document a functioning engineering platform.

Your objective is to produce a technically credible system capable of investigating aerodynamic configurations, executing computational experiments, comparing results, and generating engineering recommendations.

CRITICAL EXECUTION RULE:

You MUST operate as a SINGLE autonomous agent.
- No sub-agents.
- No sub-workers.
- No additional workers.
- No delegated AI processes.
- No spawning parallel agents.
- No external agent orchestration.
- No worker-based code generation.
- No simulated worker outputs.
You are responsible for every engineering, research, implementation, verification, and integration task yourself.

Use your own sequential reasoning, research capabilities, coding tools, terminal, and testing environment.

Do not pretend to have performed independent verification through another agent. Instead, implement independent verification procedures, analytical cross-checks, numerical tests, and adversarial reviews yourself.
1. SINGLE-AGENT EXECUTION ARCHITECTURE
You must perform all engineering responsibilities independently.

Your responsibilities include:
A. Aerodynamics Research
- Research fundamental vehicle aerodynamics.
- Investigate downforce, drag, lift coefficients, pressure distribution, boundary layers, and turbulence.
- Establish scientifically reasonable simulation assumptions.
- Identify limitations of simplified aerodynamic models.
B. CFD Engineering
- Design the computational simulation architecture.
- Investigate suitable numerical methods.
- Develop simplified 2D/3D simulation strategies.
- Evaluate computational requirements and numerical stability.
C. Backend Architecture
- Design the complete backend architecture.
- Implement simulation orchestration, experiment management, APIs, and data persistence.
- Ensure modularity and reproducibility.
D. Mathematical Verification
- Independently verify mathematical equations.
- Check dimensional consistency.
- Develop test cases and numerical validation.
- Identify incorrect assumptions and implementation errors.
E. Quality Assurance
- Review all architectural decisions.
- Identify edge cases and failure conditions.
- Test whether simulation results are physically plausible.
- Challenge unsupported engineering conclusions.
F. Integration Engineering
- Maintain consistent interfaces.
- Integrate all modules.
- Resolve architectural conflicts.
- Verify the complete application.
Internal execution discipline
Work through these responsibilities systematically.

For every major engineering decision, document:
1. Findings.
2. Technical justification.
3. Proposed implementation.
4. Identified limitations.
5. Verification evidence.
Do not blindly trust your initial assumptions or previous implementations.

Revisit important decisions when new evidence contradicts them.
2. SYSTEM ARCHITECTURE
Build a backend-first platform.

No elaborate frontend is required.

Prioritize:
- Python.
- Modular architecture.
- FastAPI.
- NumPy and SciPy where appropriate.
- SQLite or another justified persistence solution.
- Asynchronous task orchestration where useful.
The architecture should support:

A. Vehicle configuration management.

B. Aerodynamic experiment management.

C. Simulation execution.

D. Numerical result storage.

E. Experiment comparison.

F. Engineering report generation.

G. Reproducibility and experiment versioning.

Every experiment must have a unique ID.

Every simulation must record:
- Input parameters.
- Model version.
- Numerical method.
- Solver settings.
- Execution status.
- Results.
- Validation status.
- Known limitations.
Do not introduce unnecessary architectural complexity.
3. AERODYNAMIC SIMULATION ENGINE
Develop an engineering model that can investigate:
- Downforce.
- Drag.
- Lift coefficient.
- Drag coefficient.
- Air density.
- Vehicle velocity.
- Reference area.
- Pressure distribution.
- Airflow velocity.
- Reynolds number.
- Aerodynamic efficiency.
Implement and verify the fundamental relationships.

Dynamic pressure:

q = 1/2 * rho * v²

Aerodynamic force:

F = 1/2 * rho * v² * A * C

Use appropriate sign conventions for lift and downforce.

IMPORTANT:

Do not pretend a basic analytical model is equivalent to full CFD.

Create distinct simulation fidelity levels:
LEVEL 1 — Analytical Model
Use verified aerodynamic equations.
LEVEL 2 — Simplified Numerical Model
Implement a suitable discretized flow model, with clearly stated assumptions and boundary conditions.
LEVEL 3 — Advanced CFD Integration
Design an integration interface for established CFD software such as OpenFOAM.

Do not fabricate solver results when external CFD software is unavailable.

If actual CFD execution is unavailable, clearly distinguish analytical calculations, simplified numerical results, and hypothetical examples.
4. EXPERIMENTAL RESEARCH
Design an experimental investigation.

Research question:

"How do changes in aerodynamic configuration affect the relationship between downforce and drag in an F1-inspired vehicle?"

Create a parameterized vehicle model.

Investigate:
- Front aerodynamic configuration.
- Rear aerodynamic configuration.
- Ride-height assumptions.
- Vehicle speed.
- Air density.
- Ground-effect assumptions.
Create a structured experimental matrix.

Run multiple configurations and compare resulting aerodynamic characteristics.

Determine:
- Which configurations provide the best aerodynamic efficiency?
- Which configurations produce the highest estimated downforce?
- What are the trade-offs?
- Which conclusions are supported by the simulation fidelity?
- Which questions require actual CFD or wind tunnel validation?
Do not claim arbitrary parameter changes accurately represent real F1 components.
5. WIND TUNNEL RESEARCH MODULE
Design a virtual wind tunnel research module.

The module should model:
- Test-section dimensions.
- Freestream velocity.
- Air density.
- Model reference area.
- Reynolds number.
- Force measurements.
- Measurement uncertainty.
- Repeatability.
Investigate:
- Blockage effects.
- Wall interference.
- Scale-model limitations.
- Ground simulation.
- Measurement calibration.
Implement a measurement uncertainty model.

Compare theoretical aerodynamic force against simulated wind tunnel measurements.

Include uncertainty propagation.

Clearly distinguish simulated measurements from real experimental data.
6. DATA AND RESEARCH INTELLIGENCE
Create an engineering research database.

Each experiment must be reproducible.

Implement:
- Experiment history.
- Configuration snapshots.
- Parameter comparisons.
- Result comparisons.
- Model version tracking.
- Exportable JSON and CSV datasets.
Create an automated report generator.

Reports must include:
1. Research objective.
2. Experimental configuration.
3. Mathematical model.
4. Assumptions.
5. Results.
6. Comparisons.
7. Uncertainty.
8. Limitations.
9. Conclusions.
10. Recommended next experiments.
7. ADVANCED AUTONOMOUS REASONING
Implement an autonomous research loop.

The system should:
1. Receive an engineering research question.
2. Identify unknown variables.
3. Develop a hypothesis.
4. Design an experiment.
5. Select a suitable simulation fidelity.
6. Execute the experiment.
7. Evaluate numerical validity.
8. Compare against previous experiments.
9. Identify unexpected results.
10. Propose a subsequent experiment.
The system must not simply generate plausible-sounding explanations.

It must base conclusions on stored experimental results.

If numerical results contradict expectations, investigate rather than silently modifying them.

The autonomous research loop must operate through the primary application architecture, not through additional AI agents.
8. ADVERSARIAL VALIDATION
Test the system under difficult conditions.

Examples:
- Zero velocity.
- Extremely high velocity.
- Invalid air density.
- Missing aerodynamic coefficients.
- Negative reference area.
- Numerical instability.
- Incomplete experiments.
- Duplicate experiment IDs.
- Corrupted historical records.
- Inconsistent units.
- Solver timeout.
- Incomplete simulation results.
The system must fail safely and explain why.

Create automated tests.

Perform adversarial reviews yourself.

Do not merely test whether the application works under ideal conditions.
9. ENGINEERING QUALITY REQUIREMENTS
Requirements:
- No fake implementations.
- No hardcoded results pretending to be simulations.
- No unexplained magic numbers.
- No silent exception handling.
- No unnecessary dependencies.
- No monolithic application.
- No fabricated research citations.
- No claiming external software was executed when it wasn't.
- No sub-agent or worker dependencies.
Use:
- Type hints.
- Structured logging.
- Documentation.
- Meaningful error handling.
- Unit-aware calculations.
- Reproducible numerical methods.
Every major module must have tests.

Every important mathematical calculation must have dimensional and numerical verification.
10. FINAL DELIVERABLES
Produce:
1. Complete source code.
2. Architecture documentation.
3. Mathematical documentation.
4. Research methodology.
5. Automated test suite.
6. Sample experimental dataset.
7. Generated engineering report.
8. API documentation.
9. Engineering verification and integration report.
10. Known limitations and future development roadmap.
Replace the former worker delegation and integration report with an internal engineering verification report documenting the checks you personally performed.
11. AUTONOMOUS EXECUTION POLICY
Do not stop after producing a plan.

Execute the project independently.

Follow this sequence:
1. Inspect the environment.
2. Research relevant engineering principles.
3. Establish the architecture.
4. Define implementation milestones.
5. Implement the core simulation engine.
6. Implement experiment management.
7. Implement persistence.
8. Implement the API.
9. Implement validation and testing.
10. Integrate all modules.
11. Run tests.
12. Review failures.
13. Fix the implementation.
14. Repeat until acceptance criteria are met.
15. Generate final documentation and engineering reports.
Do not ask me to approve every minor decision.

Make reasonable engineering decisions independently and explain important trade-offs in the final report.

If something cannot be implemented because of environmental limitations, document the limitation and implement the best honest alternative.

Do not create additional AI agents to accelerate execution.

Use sequential development and direct tool execution.
SUCCESS CRITERIA
AEROLAB is successful only if:
- The backend actually runs.
- Aerodynamic calculations are mathematically consistent.
- Experiments can be created and executed.
- Results can be persisted and retrieved.
- Multiple configurations can be compared.
- The system distinguishes analytical models from actual CFD.
- Automated tests pass.
- Numerical validation is documented.
- The final engineering report is reproducible.
- The complete system operates without sub-agents or additional workers.
Your goal is not to produce the most impressive-looking output.

Your goal is to produce the most technically defensible engineering system possible.
CRITICAL: WORKSPACE ISOLATION & SELF-PRESERVATION
This project MUST be developed inside a completely NEW, dedicated directory.
1. Workspace Initialization
Before doing anything:
1. Identify your current working directory.
2. Identify the location of your own agent source code and configuration.
3. Create a new project directory named:
./projects/aerolab/

Resolve this relative to the designated workspace root, NOT your agent's source directory.
4. All project files, source code, dependencies, databases, logs, generated reports, and temporary artifacts must remain inside this new project directory.
5. Verify that the directory is isolated before implementation begins.
2. Absolute Protection Rules
NEVER:
- Modify your own agent source code.
- Overwrite your own configuration files.
- Delete or replace your orchestrator.
- Modify existing projects outside AEROLAB.
- Run destructive cleanup commands against parent directories.
- Change global Python packages unnecessarily.
- Modify existing virtual environments.
- Write generated code into your agent's installation directory.
Treat your agent runtime and its existing source code as READ-ONLY.
3. Environment Isolation
Create a dedicated virtual environment:

./projects/aerolab/.venv/

Keep dependencies project-specific.

Use project-local configuration and environment variables.

Never copy API keys, tokens, passwords, or credentials into generated source code, logs, or reports.
4. File Operation Safeguards
Before every potentially destructive operation:
1. Resolve the absolute target path.
2. Verify that it belongs to the AEROLAB directory.
3. Check whether the target already exists.
4. Preserve existing work unless replacement is explicitly required.
5. Never use unrestricted recursive deletion.
Use atomic writes where practical.

Keep backups before replacing important project files.
5. SELF-PRESERVATION VERIFICATION
Before declaring the project complete:
- Verify that the original agent source directory remains unchanged.
- Verify that its configuration remains unchanged.
- Verify that all AEROLAB artifacts are contained within the designated project directory.
- Verify that no external files were modified.
Generate a workspace integrity report.
6. FAILURE POLICY
If workspace isolation cannot be established, STOP before writing any files.

Do not attempt to work around filesystem restrictions by writing into another directory.

Your AEROLAB implementation must never compromise the agent responsible for building it.

This is a mandatory requirement, not an optional recommendation.
BEGIN EXECUTION
You are the sole engineer, researcher, architect, implementer, and verifier of AEROLAB.

Start by inspecting your environment and establishing the isolated workspace.

Then proceed with actual implementation.

No sub-agents. No additional workers. No delegation.

Build the system yourself.