import json
import tempfile
import unittest
from pathlib import Path
from tools.validate_records import validate

class RegistryTest(unittest.TestCase):
    def test_catalogue(self):
        records,errors=validate(Path(__file__).resolve().parents[1])
        self.assertTrue(records)
        self.assertEqual(errors,[])
    def test_duplicate_missing_and_unsupported_compatibility(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp); p=root/"components"; p.mkdir()
            d={"schema_version":"0.1","id":"component_design:test","revision":1,"kind":"component_design","title":"Test","status":"draft","summary":"Test","rights":{"status":"pending","expression":None,"note":"Test"},"claims":[],"artifacts":[],"links":[{"relation":"compatible_with","target":{"id":"component_design:other","revision":1},"assertion":"Test","scope":"Test","evidence_class":"H","sources":[]}]}
            for name in ("a","b"):
                (p/f"{name}.record.json").write_text(json.dumps(d))
            _,errors=validate(root)
            for message in ("duplicate","unresolved reference","compatibility requires"):
                self.assertTrue(any(message in e for e in errors))
