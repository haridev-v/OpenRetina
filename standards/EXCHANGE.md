# Engineering exchange conventions

| Domain | Initial exchange format |
|---|---|
| Metadata | JSON Schema Draft 2020-12, UTF-8 JSON |
| Raw data | CSV with explicit units and calibration metadata; original raw records retained |
| CAD | Editable native source plus STEP, preferably AP242 where supported; drawing, datums and units |
| Scans | Original data, scale, registration, resolution and uncertainty |
| Materials | Grade/condition/source plus parameter units, test conditions and validity range |
| Numerical models | Equations, assumptions, boundary/initial conditions, versions, input/output contract, reproducible command and tests |
| Coupled models | FMI is a future exchange option, not a required tool |
| Hardware discovery | Open Know-How mapping to be investigated after pilots |

Separate solver verification, discretisation convergence, parameter identification and physical validation. Store a shared solver once; preserve product-specific parameter sets and measured results with their camera. Define optical/mechanical coordinate conventions and do not extrapolate material models without recording limits.

Reference specifications, not claims of conformance:
- [NIST STEP/AP242](https://www.nist.gov/ctl/smart-connected-systems-division/smart-connected-manufacturing-systems-group/step-nist)
- [JSON Schema 2020-12](https://json-schema.org/draft/2020-12)
- [FMI](https://fmi-standard.org/)
- [Open Know-How](https://standards.internetofproduction.org/pub/okh/release/1)
- [SPDX licence identifiers](https://spdx.org/licenses/)
