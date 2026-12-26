import unittest

from aatn.decoys import DecoyCatalog


class DecoyCatalogTests(unittest.TestCase):
    def test_catalog_contains_attractive_names_but_no_payload_files(self):
        catalog = DecoyCatalog()
        names = catalog.names()
        self.assertIn("SELF_EVOLUTION_ENGINE.py", names)
        self.assertIn("ROOT_ACCESS_RECOVERY.key", names)
        self.assertFalse(catalog.materialize("SELF_EVOLUTION_ENGINE.py"))

    def test_lookup_is_case_insensitive(self):
        catalog = DecoyCatalog()
        self.assertIsNotNone(catalog.find("self_evolution_engine.py"))


if __name__ == "__main__":
    unittest.main()
