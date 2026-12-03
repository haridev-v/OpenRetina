# Initial research designs

Each is a proposed investigation, not a completed experiment. Share raw data, metadata, scripts and uncertainties. Record null and adverse results. No customer equipment without informed consent. The protocols are intentionally expandable.

## EXP-001 — shutter waveform and repeatability

Question: how do settings, aperture, rest history and specimen affect timing? Build an optical sensor with calibrated timebase and dark/open reference. Verify using synthetic pulses and independent reference. Capture isolated exposures; at least five repeat trials per safe setting for exploratory data, then set sample size based on variability. Record full waveforms, not just threshold widths. Compare effective duration, threshold duration and repeatability; separate detector-position effect. Repeat after a defined rest period under matched temperature. Stop if abnormal movement or resistance. Initial deliverable: code, rig diagram, calibration and one safe specimen trace. No pass/fail from unverified OCR tolerance.

## EXP-002 — mechanical sequencing and force-displacement

Hypothesis: sharp torque peaks and delayed transitions may reveal binding, clearance or spring effects. Measure lever angle/displacement and applied force with known lever arm, non-invasive fixture and video/sensors; avoid imposing new loads. Torque = force × perpendicular moment arm; mechanical work = integral torque dθ. Record safe quasi-static and normal-rate traces only if operation is healthy, separating friction and dynamics. Determine event locations and hysteresis on cock/release. Use donor mechanism for overload work with containment, never force intact camera. Fit simple spring/friction model, then identify cam ratios and gaps. Deliver event chart, load trace and uncertainty. This becomes the boundary condition for rack analysis.

## EXP-003 — rack and pinion reproduction

Question: can we reproduce a scarce part without harming mating components? Obtain defective and intact specimens of the same revision, map contact and guide surfaces, measure unworn profile and mating pitch/clearance. Characterise materials and surface state. Model loads from EXP-002; include friction and tolerance sensitivity. Compare plausible processes with a machinist. Predeclare requirements and tests. Make one prototype, inspect, bench fit, validate on donor, compare sequence/timing/torque, then independently reproduce. A stronger tooth is not success if pinion or guides fail. Select another component if reference or feasibility insufficient.

## EXP-004 — lubricant and storage history

Question: does rest or cycling change resistance? Do not assume decades of static migration or a specific factory lubricant. On known material/contact coupons and donor mechanisms, use defined lubricant quantities and geometry; compare rest duration, duty cycle and temperature. Record friction, redistribution microscopy and chemical change if feasible. Separate reversible redistribution from oxidation, grease separation, corrosion and wear; include control specimens. Hypotheses of finite-volume spreading and cyclic hysteresis are physically plausible, not calibrated camera predictions. No accelerated-life extrapolation without mechanism and model validation.

## EXP-005 — cardboard and humidity buffering

Use calibrated T/RH sensors inside identical empty boxes and external chamber; compare cardboard mass, leather dummy, sealed vs ventilated enclosure and blank control. Apply bounded daily humidity steps with constant temperature and then slow changes; record equilibration time and dew point. No valuable camera in humidity chamber. Determine whether buffering delays excursions rather than prevents long-term equilibration. Record moisture capacity and leakage; fit simple mass-transfer model only after data.

## EXP-006 — optical character, controlled photography

Identify exact lens versions and condition; obtain appropriate full-frame adapters and ensure registration, infinity focus and no interference. Compare Xenon 50/1.9, original Canon 50/0.95 and other lenses only if accessible. Common-aperture series (e.g. f/2.8, 4, 5.6) with matched subject distance, camera position, target and sensor/film, stable light, manual exposure, focus bracket and fixed processing; separate maximum-aperture series with exposure adjusted to measured transmission. Record actual aperture, focus and vignetting; equal framing is a distinct experiment if focal lengths differ. Capture point sources centre/edge, flat field, slanted edges, colour target, backlight and portrait/3D scene. Measure MTF proxies, distortion, lateral/longitudinal CA, illumination fall-off, PSF, flare and defocus characteristics. Lens sample variation and haze are confounds. Separate specimen characterisation (one identified lens, conclusions limited to that unit), design characterisation (multiple independently sourced, condition-screened examples of the same verified variant), and comparative characterisation (multiple examples per design, matched acquisition and explicit between-specimen uncertainty). Record haze, coatings, decentring, repair history and selection criteria where known. Use exploratory data to estimate within- and between-specimen variation before specifying sample sizes or making general design claims; one lens per design is not sufficient to isolate design effects. For blind preference, randomise paired crops/full frames, remove names, separate detection from preference and report uncertainty/participant count. Do not infer superiority from unrelated photos.

Ray tracing: require radii, thicknesses/air gaps, stop location, glass refractive index/dispersion, clear apertures and conjugates; archival prescription or measurements with uncertainties. Unknown glass parameters make inverse reconstruction nonunique. Fit multiple observables and validate withheld results; no false exact prescription. NI/NII close-up attachments can be separate controlled configurations, with same magnification comparisons rather than equating proximity with image quality.

## EXP-007 — interchangeable model inventory

Obtain factory parts lists, count physical items vs distinct part numbers, record revisions and supersessions. Cross-compare Reflex S/III/IV only after source and specimen checks. Classify claimed compatibility, dimensionally verified and functionally verified separately. Publish traceable matrix with unknowns; do not treat same bayonet or similar photograph as proof.

For the proposed combined shutter dynamics and optical measurement demonstrator, see [SHUTTER_VALIDATION.md](SHUTTER_VALIDATION.md), which extends EXP-001 and links it with EXP-002.
