# Engineering framework

A question needs no template. A qualified replacement needs evidence. Apply this framework proportionately; it is not a mandatory form for every discussion.

## Evidence classes

Use A = archival statement with exact edition/page; O = observation with specimen and date; M = measurement with method and uncertainty; H = hypothesis/assumption; I = inference (show reasoning); S = simulation (include model, conditions, convergence/sensitivity); V = validated claim (requirements and test evidence). Evidence class is not a confidence score. Multiple independent M records may support V; an unverified simulation cannot be relabelled V. Contradictions remain visible. Record provenance, uncertainty and applicable variants.

## Configuration and lifecycle

Use IDs such as OR-041-CK-001 for a project part, SP-001 for specimen, EXP-001 for experiment and DEC-001 for decision. IDs are local and not Kodak numbers. Distinguish physical occurrence from part design; one design may occur many times. Record version and change history, source, license, material, nominal dimensions, measured deviations, interfaces and status. Preserve raw data immutable or versioned; never overwrite as-found measurements with fitted nominal geometry. Use SI units with explicit mm, N, N·mm, ms; temperatures °C and conversions explicit. Keep editable CAD source and STEP exchange plus human-readable drawing; STEP alone is not the design source. NX or other proprietary exports may be exploratory, but public reproducibility requires an accessible editable representation or documented reconstruction route.

Three design families: `reference` (as-found and inferred factory nominal separated), `compatible` (functional equivalent), `enhanced` (measurable improvement, preferably reversible). All start `draft`; `measured` indicates data exists, `prototype` means manufactured, `verified` means specified requirements met, `qualified` means system-level evidence and independent review for a stated variant/use envelope. `retired` and `superseded` retain history. Status is not automatic progression; failed results remain visible. No claim of compatibility without fit, function and relevant revision checks.

## Minimum release evidence for a replacement part

1. Functional requirements and failure analysis; identify mating components and load paths.
2. Traceable as-found measurements (including uncertainty), reconstruction logic and unresolved assumptions.
3. Editable CAD, exchange file, drawing with functional datums and tolerances, material specification, heat/surface treatment, process/inspection plan; distinguish mandatory characteristics from suggested manufacturing route.
4. Independent design/manufacturability review. Assess system consequences, over-strengthening, clearance, debris, spring/energy, alignment, compatibility and reversibility.
5. Inspection on the actual prototype/batch; assembly evidence; baseline comparison; tests linked to requirements and acceptance criteria; operating envelope and limits; adverse/failed results.
6. Independent review of test evidence by two reviewers covering relevant functions. For a public qualified hardware release, independent reproduction on another identified specimen or clearly limited qualification with justified external replication plan; no claim of universal interchangeability.
7. Installation/removal instructions, service notes, version, licence and known risks. A change to fit, material, heat treatment or supplier process may require requalification. Release labels describe the evidence, not a warranty.

## Simulation quality

Define the question before choosing FEM or multibody software. Start with kinematics, energy and free-body diagrams. State dimensions, units, loads, contact/friction, spring laws, tolerances and missing parameters. Compare simplified analytical and numerical solutions; perform convergence and sensitivity studies; propagate uncertain inputs; correlate to force/event observations. FEA cannot discover an absent material specification by itself. An optimisation objective must be system-level (e.g. lower peak torque without loss of guard clearance, strength, energy margin or shutter accuracy). Report negative findings and non-uniqueness.

## Records and review

A simple record may be a Markdown paragraph with links. For consequential changes use [decision template](../templates/decision.md), [part record](../templates/part.md) and [experiment record](../templates/experiment.md) as needed. Requirements and evidence live together in [requirements.csv](requirements.csv). A numerical target is provisional unless tied to a verified source or adopted after baseline measurement. No self-approval of consequential work; see [governance](../governance/MECHANISMS.md).
