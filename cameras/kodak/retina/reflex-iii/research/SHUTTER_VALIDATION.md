# First engineering demonstrator — shutter motion and optical transmission

Status: proposed research programme (v0.2); not a validated model, hardware design or camera repair instruction. Extends EXP-001/002 in [experiments](experiments.md). The existing [Python analyser](../../../../../tools/README.md) integrates measured or synthetic traces; it does not predict blade motion.

## Research question

Can a minimally parameterised mechanical model predict the transient optical transmission of a specific leaf shutter, including opening, dwell and closing, within a stated uncertainty and operating envelope? Which parameters and interfaces actually determine exposure error?

## Stage 0 — model architecture and evidence

Identify the exact shutter and camera variant from documentation and specimen observations. Map blade pivots, actuator geometry, travel stops, drive springs and event guards; distinguish measured, inferred and unknown parameters. Use a healthy camera non-invasively and a donor or dedicated fixture for intrusive tests, with owner permission. No forced cycling, unapproved dismantling, or customer equipment. Begin with a generic mechanism if physical dimensions are unavailable; label every assumed parameter.

## Stage 1 — instrumentation and forward model

A stable light source, photodiode, linear amplifier and traceable timebase form the optical measurement chain. Characterise dark offset, linearity, saturation, bandwidth, gain, sampling convergence, illumination uniformity and detector geometry. Use an independent timing reference, and match aperture/field geometry between open-reference and exposure measurements. Capture raw traces and metadata. A single central detector may not represent the entire image plane.

Represent the blade and actuator kinematics using generalized coordinates q. A candidate dynamic formulation is M(q) qdd + C(q,qd) + dV/dq + Q_friction = Q_drive + J(q)^T lambda, with contact/stop constraints and events, where the terms describe inertia, velocity-dependent effects, elastic potential, friction, driving forces and constraint reactions. Start simpler (prescribed kinematics or a one-coordinate spring/inertia model); add contact, impact, backlash or flexible blades only when measurements justify them. Record masses, inertia, spring characteristics, geometry, units, boundary conditions and source. Do not identify an assumed spring constant as a factory specification.

Map the aperture from the overlap of the moving blade openings and limiting pupil. For uniform illumination and a correctly chosen conjugate plane, a normalized open-area ratio is a useful first optical model. For nonuniform illumination, vignetting or spatially selective detectors, integrate transmitted intensity using the actual optical geometry and account for the instrument response. Compare predicted *signals* to measured signals under equivalent conditions. The time integral of normalized transmission is the effective exposure; the 5% threshold width is a separate instrument-defined quantity. Neither is automatically equivalent to the factory total-time convention.

## Stage 2 — numerical verification

- Check geometry and contact/event sequencing against simple analytic limiting cases.
- Test units, energy balance where applicable, and time-step/event localisation convergence; report frictional dissipation and impact model assumptions.
- Verify aperture-area calculation against independent geometry or controlled masks; verify optical integration with synthetic waveforms and analytic integrals.
- Quantify numerical and sensor discretisation separately. Choose tolerances relative to the planned measurement uncertainty rather than asserting camera acceptance limits without evidence.

## Stage 3 — parameter measurement and calibration

Capture synchronized blade/actuator motion with high-speed imaging or suitable independent displacement sensing where physically accessible and safe. Establish frame rate, exposure blur, spatial calibration, perspective error and time synchronization. Record shutter settings, aperture, ambient conditions, specimen identity, prior rest and repeat index. Estimate geometry, inertia, spring and friction parameters independently where feasible; fixture measurements may differ from assembled operation. A transmission waveform alone cannot uniquely identify internal dynamic parameters. Examine sensitivity, parameter correlations and identifiability; report non-unique fits or bounds, not fictitious precision.

Use a subset of settings/repeats for parameter identification and reserve distinct settings/repeats for held-out validation. Repeat measurements under defined conditions; choose sample sizes and predeclare metrics/acceptance after calibration and exploratory repeatability measurements but before inspecting validation results. Keep the raw data, calibration and fitted parameters versioned.

## Stage 4 — validation and integration

Compare predicted and measured blade position/event times where available, effective exposure, threshold duration, opening/closing transition shape and normalized waveform residuals. Report bias, repeatability, measurement uncertainty, model-form uncertainty and held-out errors. Use uncertainty-aware acceptance bands justified by intended use and instrument capability; avoid retrospective threshold changes. Failure means refine, constrain scope or report the discrepancy. A fit on calibration data is not independent validation.

| Gate | Evidence required | Permitted claim |
|---|---|---|
| G0 | Traceable geometry or explicitly hypothetical generic geometry | Conceptual model |
| G1 | Verified numerical/optical implementation and calibration bench tests | Verified implementation; not a validated camera model |
| G2 | Specimen-specific data, calibration and uncertainty | Measured specimen and calibrated model inputs |
| G3 | Held-out waveform and independent motion/event evidence within predeclared criteria | Validation for that specimen, settings and scope only |
| G4 | Additional specimens/variants and reproducibility, with interface evidence | Broader qualified scope only as supported |

A useful first result may be a documented negative result, an instrument uncertainty study or a verified generic mechanism. Once G3 is supported, extend the event model to mirror, diaphragm, cap and winding interfaces. Do not claim a full digital twin from a CAD assembly or a single waveform.

## Deliverables

Editable model and source, parameter register with evidence/units/uncertainty, rig schematic and calibration, raw waveform and motion data, verification tests, held-out validation report, limitations and reproducible execution instructions. Link the [engineering framework](../../../../../engineering/FRAMEWORK.md), [specimen intake](../verification.md) and [backlog](BACKLOG.md). No proprietary employer data, unlicensed archival scans or customer-identifying records.
