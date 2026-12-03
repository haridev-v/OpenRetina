# OpenRetina — precision camera engineering

**Understand it. Reconstruct it. Make it better.**

Can we keep a 1960s mechanical camera repairable indefinitely — and learn enough about its engineering to improve it?

OpenRetina is an independent, collaborative engineering initiative beginning with the Kodak Retina Reflex III (type 041, 1961–1964). Its leaf shutter, mirror, capping plate, diaphragm and film advance form a miniature mechanical control system. Reconstructing geometry is only the beginning: we want to understand the motion, load paths, timing, materials, tolerances and manufacturing decisions that make the system work.

## First engineering demonstrator: a measurable shutter model

Develop an independently calibrated optical measurement rig and a mechanical model of blade motion. Predict optical transmission from that motion, compare it against measured waveforms, and investigate what the model gets wrong. Extend the model to the camera's mechanical sequencing when the evidence supports it.

- [Validation programme](research/SHUTTER_VALIDATION.md) — mechanical modelling, experiments, uncertainty and acceptance gates.
- [Shutter waveform analyser](tools/README.md) — existing Python tool; synthetic data and unit tests, not a mechanical simulator or calibrated instrument.
- [Functional architecture](engineering/architecture.md) — preliminary subsystem decomposition and interface questions.
- [Open research problems](research/BACKLOG.md) — small, independent investigations and longer projects.

Run the existing synthetic demonstration from the repository root with Python 3.10 or newer:

```sh
python tools/shutter_trace.py data/synthetic_shutter.csv --dark 0.1 --open-reference 1.1
python -m unittest discover -s tests -v
```

## Collaborate

No camera, professional qualification, assignment or ongoing commitment is required. Ask a question, identify an overlooked constraint, share a repair observation, suggest a measurement method or propose a competing model. A question does not obligate its author to solve it.

[Start with a small investigation](GETTING_STARTED.md) or [raise an issue](https://github.com/haridev-v/OpenRetina/issues/new/choose).

Other research directions include reconstructing mechanical interfaces, reproducing obsolete components, investigating tribology and storage, developing test instruments, and comparing optics. Individual lenses can be characterised, but claims about an optical design or comparisons between designs require appropriately sampled, condition-controlled specimens. A generic modelling and documentation framework may eventually support other cameras; the Reflex III remains our first demonstrator.

## Current status

**Founding draft v0.2 — 3 December 2026.** No physical camera has been inspected by this project. No replacement hardware is qualified. The first specimen is expected but not yet received. The architecture and experiments are proposed. The shutter-analysis software has synthetic tests, not instrument validation; the mechanical shutter model is not yet implemented. The constitution is provisional, not collectively ratified, and independent conduct contacts have not yet been appointed. The repository is public; the proposed open licences have not yet been formally applied.

## Reference material

| Interest | Resource |
|---|---|
| Safe specimen intake and tests | [Verification](engineering/verification.md) |
| Reverse engineering and manufacturing | [Remanufacturing](engineering/remanufacturing.md) |
| Experiments and roadmap | [Experiments](research/experiments.md), [Roadmap](research/ROADMAP.md) |
| Evidence and historical research | [Foundation study](research/FOUNDATION_STUDY.md), [Sources](research/SOURCES.md) |
| Contributing and engineering review | [Contribution guide](CONTRIBUTING.md), [Engineering framework](engineering/FRAMEWORK.md) |

## Shared foundation

Ask freely. Challenge any decision. Share what you learn. Review consequential changes using evidence. Participate across disciplines. No permanent technical hierarchy or founder veto. Original knowledge is intended to remain freely accessible; paid services may sustain research, but commercial operations are not yet offered.

The [Preamble](PREAMBLE.md), [Constitution](CONSTITUTION.md), [Operating framework](governance/MECHANISMS.md) and [Conduct](CODE_OF_CONDUCT.md) establish provisional founding terms from day one. They exist to enable engineering, not to require approval for questions or independent investigation. See [licensing status](LICENSES/README.md) and [launch readiness](LAUNCH.md) for current constraints.

OpenRetina is a working name for this precision-camera initiative, independent of Kodak, Schneider, Deckel and the unrelated [OpenRetina neural-modelling toolkit](https://open-retina.org/). No trademark clearance or affiliation is claimed.
