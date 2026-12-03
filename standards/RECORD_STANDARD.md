# Shared engineering record standard — OR-ERS 0.1

## Minimum catalogue contract

One UTF-8 JSON object per *.record.json under cameras, components, mechanisms, materials, analysis, manufacturing or experiments. Core fields: schema_version, id, revision, kind, title, status, summary, rights, claims, links, artifacts. Optional extensions contain domain data. Informal questions, sketches and discussion need no template.

Stable IDs use kind:namespace.slug (lowercase ASCII); positive integer revision identifies a version. IDs are not filenames, serial numbers or original part numbers. A design is distinct from an installed occurrence and a physical specimen. Keep old identifiers as aliases. Once referenced in a released record, do not silently edit that revision; increment revision and retain prior version with a supersedes relation. The catalogue initially resolves local ID/revision pairs; future federation needs explicit repository namespace and immutable version references.

Kinds include product, assembly, component_family, component_design, occurrence, specimen, mechanism, material, material_model, method, solver, experiment, requirement and example. Status is proposed, draft, measured, verified, qualified or retired. Status applies only to specified evidence and scope. Qualification requires independent engineering review, not schema acceptance.

## Evidence and quantities

Claims distinguish A archival, O observation, M measurement, H hypothesis, I inference, S simulation, V validated. Each includes a statement and source locators with details; H may be unsourced if explicitly hypothetical. Sources are repository-relative paths or URLs, with edition/page, test record or dataset details. A measured quantity has numeric value, unit, uncertainty (null if unknown) and uncertainty_note (method, coverage or reason unknown). Specify whether values are as-found, inferred nominal, assumed, fitted or specified; do not confuse uncertainty with manufacturing tolerance. Use SI units or explicitly named practical units and conversions; rad for angles, 1 for dimensionless. Record reference frames and sign conventions.

## Relationships

Each link specifies relation, exact target ID and revision, assertion, scope, evidence class and sources. Relations: contains, instance_of, implements, uses, investigates, derived_from, supersedes, evidence_for, compatible_with. Investigates marks an open question. Uses is a dependency, not a licence grant. Compatibility must be a scoped validated claim with sources and independent review; never infer it from family membership or assume symmetry/transitivity. Keep unknown relationships as questions, not dangling catalogue links.

Shared families describe function and common vocabulary; specific designs capture geometry, tolerances, material and manufacturing; occurrences capture quantity, position, interfaces and variant; specimen measurements remain individually traceable. Generic material and spring models are not historical material specifications.

## Artifacts and rights

Artifacts reference repository-root-relative files, roles and descriptions. Preserve editable source, exchange files, data, calibration and test provenance. Rights status: pending, licensed, external or restricted; expression is SPDX or null; note records scope and provenance. Pending is not a grant. Do not upload unauthorised scans, employer IP or identifying data. See [licensing](../LICENSES/README.md).

The local checker rejects duplicate ID/revision, unresolved references, missing files, unsupported compatibility claims and basic malformed records. Full JSON Schema checks and human verification remain distinct. Change the standard openly through the [operating framework](../governance/MECHANISMS.md); no mandatory CAD or simulation tool.
