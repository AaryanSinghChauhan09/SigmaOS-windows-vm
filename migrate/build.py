#!/usr/bin/env python3
"""Build the importer's release files.

    migrate/build.py --version v0.7.0 --output DIR
    migrate/build.py --variant omarchy --version v0.7.0 --output DIR

writes DIR/try-sigmaos-import.pyz (a zip application with a python3
shebang) and DIR/try-sigmaos-import.sh (the bootstrap that checks the .pyz
against the digest recorded in it). The .pyz is reproducible: the same
sources and version give the same bytes.

--variant omarchy emits the same importer under the wire names the Omarchy
guest uses (try-omarchy-import.*, omarchy_import): the guest's own scripts
and contract tests only know those names, while the release asset keeps the
SigmaOS names.
"""

import argparse
import hashlib
import io
import os
from pathlib import Path
import re
import zipfile

HERE = Path(__file__).resolve().parent
PACKAGE = HERE / "sigmaos_import"
TEMPLATE = HERE / "try-sigmaos-import.sh.in"
TIMESTAMP = (2026, 1, 1, 0, 0, 0)
VERSION_PATTERN = re.compile(r"v?[0-9]+\.[0-9]+\.[0-9]+(-[0-9A-Za-z.]+)?|dev")

# Ordered so the longest, most specific names transform first; every entry is
# a byte-level rename of the SigmaOS wire names to the Omarchy ones the guest
# speaks. The result must stay byte-identical to a hand-renamed copy: the
# guest contract tests pin digests of the payloads these names appear in.
OMARCHY_TOKENS = (
    (b"try-sigmaos-import", b"try-omarchy-import"),
    (b"try-sigmaos-export", b"try-omarchy-export"),
    (b"try-sigmaos", b"try-omarchy"),
    (b"Try SigmaOS", b"Try Omarchy"),
    (b"TRY SIGMAOS", b"TRY OMARCHY"),
    (b"Try-SigmaOS", b"Try-Omarchy"),
    (b"sigmaos_import", b"omarchy_import"),
    (b"SigmaOS", b"Omarchy"),
    (b"SIGMAOS", b"OMARCHY"),
    (b"sigmaos", b"omarchy"),
)


def _renamed(data):
    for old, new in OMARCHY_TOKENS:
        data = data.replace(old, new)
    return data


def _add(archive, name, data):
    info = zipfile.ZipInfo(name, TIMESTAMP)
    info.external_attr = 0o644 << 16
    info.compress_type = zipfile.ZIP_DEFLATED
    archive.writestr(info, data)


def build_pyz(version, variant="sigmaos"):
    package = "omarchy_import" if variant == "omarchy" else "sigmaos_import"
    buffer = io.BytesIO()
    with zipfile.ZipFile(buffer, "w") as archive:
        for path in sorted(PACKAGE.glob("*.py")):
            data = path.read_bytes()
            if path.name == "__init__.py":
                stamped = data.replace(b'VERSION = "dev"', f'VERSION = "{version}"'.encode())
                if stamped == data and version != "dev":
                    raise SystemExit("could not stamp the version into __init__.py")
                data = stamped
            if variant == "omarchy":
                data = _renamed(data)
            _add(archive, f"{package}/{path.name}", data)
        main = f"import sys\n\nfrom {package}.cli import main\n\nsys.exit(main())\n"
        _add(archive, "__main__.py", main.encode("utf-8"))
    return b"#!/usr/bin/env python3\n" + buffer.getvalue()


def build_script(version, digest, variant="sigmaos"):
    text = TEMPLATE.read_text(encoding="utf-8")
    if variant == "omarchy":
        text = _renamed(text.encode("utf-8")).decode("utf-8")
        # The guest-facing bootstrap fetches the importer from the upstream
        # Omarchy release stream, not from this repository's SigmaOS assets.
        text = text.replace("AaryanSinghChauhan09/Omarchy-windows-vm",
                            "omacom/try-omarchy-windows")
    text = text.replace("@VERSION@", version).replace("@SHA256@", digest)
    if "@" in text.replace("${arguments[@]}", "").replace("$@", ""):
        raise SystemExit("unreplaced placeholder in the bootstrap script")
    return text.encode("utf-8")


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--version", required=True, help="release tag, for example v0.7.0")
    parser.add_argument("--output", required=True, type=Path)
    parser.add_argument("--variant", choices=("sigmaos", "omarchy"), default="sigmaos",
                        help="wire names to emit; omarchy is the guest's contract")
    args = parser.parse_args()
    if not VERSION_PATTERN.fullmatch(args.version):
        raise SystemExit(f"invalid version {args.version}")
    args.output.mkdir(parents=True, exist_ok=True)
    prefix = "try-omarchy-import" if args.variant == "omarchy" else "try-sigmaos-import"
    pyz = build_pyz(args.version, args.variant)
    digest = hashlib.sha256(pyz).hexdigest()
    for name, data in ((f"{prefix}.pyz", pyz),
                       (f"{prefix}.sh", build_script(args.version, digest, args.variant))):
        path = args.output / name
        path.write_bytes(data)
        os.chmod(path, 0o755)
        print(f"{hashlib.sha256(data).hexdigest()}  {name}")


if __name__ == "__main__":
    main()
