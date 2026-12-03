# Interoperability standards — proposal 0.1

- [Core record standard](RECORD_STANDARD.md)
- [Functional and interface representation](FUNCTIONAL_REPRESENTATION.md)
- [CAD, simulation and experimental exchange](EXCHANGE.md)
- [JSON schema](schema/record.schema.json)
- [Minimal template](templates/record.example.json)
- [Migration and review decision](MIGRATION.md)

Run `python tools/validate_records.py` for catalogue checks and `python -m unittest discover -s tests -v` for software checks. The checker implements local reference and basic integrity rules, not full JSON Schema validation or physical verification. This is a proposed project convention; it does not claim international standards compliance. No schema is required to ask a question.
