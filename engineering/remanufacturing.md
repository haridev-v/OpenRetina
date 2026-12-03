# Reverse engineering and remanufacturing protocol

**Do not dismantle a healthy camera just to build the database.** Use a donor, failed component or expressly authorised specimen. Follow the exact model's manual and seek repair expertise. Do not force a cocking or release mechanism; springs can release unexpectedly. Do not casually abrade unknown coatings or expose optical cements to solvents. Use appropriate containment, eye protection and professional handling of unknown materials. Do not attach vintage high-voltage flash units to unqualified electronics.

## Phase A — establish function before geometry

Record the symptom, as-found configuration, previous repairs if known, revision, original part number, photos with scale and orientation, and mating interfaces. Identify what the part actually does: transmits torque, constrains motion, sets a datum, blocks a transition, stores energy or controls light. A failure at a rack tooth may be caused by downstream binding. Measure the load path, travel and free movement before replacing anything. Keep original parts labelled and recoverable.

## Phase B — geometry and materials

Use calibrated instruments appropriate to feature size. Caliper resolution is not measurement accuracy; for thin blades or gear teeth use optical microscopy/profile measurement, reference artefacts, appropriate measuring force and repeated measurements. Record temperature, calibration, repeatability, alignment, edge detection, uncertainty, specimen wear and operator. Select functional datums from assembly contacts rather than cosmetic edges. Measure undamaged teeth and mating gear; infer pitch/profile and backlash from multiple points. For stamped parts distinguish formed geometry, thickness, burr side, residual stress and flatness. Use multiple specimens to estimate variation; do not derive production tolerance from one worn sample.

Material identification: appearance/magnetism is screening only; XRF may miss carbon and light elements and does not determine heat treatment. Hardness tests can be destructive or inappropriate on thin parts; use sacrificial specimens. Where needed use metallography, composition and surface/coating examination by competent labs. Determine load, stiffness, hardness, wear pairing, corrosion, fatigue and finish requirements before choosing a modern alloy. Do not claim a modern lubricant equivalent from viscosity alone; base oil, thickener, additives, migration and material compatibility matter.

## Phase C — process selection (candidate routes)

| Family | Likely feasible routes | Qualification concerns |
|---|---|---|
| Rack/cam | Wire EDM, micro-milling, stamping if justified | Profile, root stress, burr/recast, thickness, surface hardness, mating wear |
| Pinion | Precision gear cutting, EDM for suitable geometry | Module/profile, concentricity, runout, backlash, hardness gradient |
| Shaft/bushing | Turning, grinding, honing | Fit, cylindricity, surface finish, lubrication/compatibility |
| Leaf/coil spring | Qualified spring fabrication, forming and heat treatment | Spring rate, preload, set, fatigue, end geometry |
| Shutter blade | Photoetching or precision sheet process, only after material/flatness study | Mass, inertia, overlap/light-tightness, friction, corrosion, coating and edge burr |
| Meter cord | Compatible modern fibre, only after characterisation | Diameter, bend fatigue, creep, stretch, drum traction, terminations |
| Seals | Suitable low-outgassing sheet/foam cut to fit | Compression, ageing, adhesive, optical contamination |
| Chassis | CNC only for justified damage; preserve original | Datum stack-up, rigidity, thermal expansion, assembly fit |

These are process candidates, not approved specifications. Consult a toolmaker before designing for a process. Consider low-volume costs, inspection availability, lead times, material traceability and batch variation. Prototype initially in a donor or fixture. Add a sacrificial overload provision only after system analysis; do not assume the original rack was a deliberate fuse. For coated surfaces, validate contact behaviour before introducing hard coatings.

## Phase D — qualification

Define acceptance criteria before prototype tests. Perform dimensional inspection, low-energy fixture checks, fit and clearance, dry operation within known safe load, full system sequence, shutter timing, film protection and frame/focus checks. Compare with original healthy baseline. Check relevant environmental/ageing and endurance outcomes on donor/test rigs, not pristine or customer cameras. Failure means investigate, not force or adjust away evidence. Record actual process route and supplier-specific deviations, revisions and test results. Use [part record](../templates/part.md) and [verification](verification.md).
