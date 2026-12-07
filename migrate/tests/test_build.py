"""The omarchy variant must carry the guest's wire names and nothing else."""
import io
import unittest
import zipfile

import build


class VariantTests(unittest.TestCase):
    def test_sigmaos_variant_keeps_sigmaos_names(self):
        pyz = build.build_pyz("v0.0.0-test")
        with zipfile.ZipFile(io.BytesIO(pyz)) as archive:
            names = archive.namelist()
        self.assertIn("sigmaos_import/cli.py", names)
        self.assertIn("__main__.py", names)
        self.assertFalse(any(name.startswith("omarchy_import/") for name in names))

    def test_omarchy_variant_renames_every_wire_name(self):
        pyz = build.build_pyz("v0.0.0-test", "omarchy")
        with zipfile.ZipFile(io.BytesIO(pyz)) as archive:
            names = archive.namelist()
            payload = b"".join(archive.read(name) for name in names)
        self.assertIn("omarchy_import/cli.py", names)
        self.assertIn("__main__.py", names)
        self.assertFalse(any(name.startswith("sigmaos_import/") for name in names))
        for token in (b"sigmaos", b"SigmaOS", b"SIGMAOS", b"try-sigmaos"):
            self.assertNotIn(token, payload)
        self.assertIn(b"from omarchy_import.cli import main", payload)

    def test_omarchy_bootstrap_uses_the_upstream_release_stream(self):
        script = build.build_script("v0.0.0-test", "0" * 64, "omarchy")
        text = script.decode("utf-8")
        self.assertIn("try-omarchy-import.pyz", text)
        self.assertIn("omacom/try-omarchy-windows", text)
        self.assertNotIn("sigmaos", text)


if __name__ == "__main__":
    unittest.main()
