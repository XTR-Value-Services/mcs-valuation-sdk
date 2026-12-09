"""Verify the exact reviewed wheel before publishing it to PyPI."""
import argparse
from email.parser import BytesParser
import hashlib
import json
from pathlib import Path
import re
import zipfile


def verify(directory, manifest, version):
    if not re.fullmatch(r"[0-9]+\.[0-9]+\.[0-9]+(?:rc[0-9]+)?", version):
        raise ValueError("Unsupported release version")
    filename = f"mcs_valuation_sdk-{version}-py3-none-any.whl"
    if manifest != {"version": version, "filename": filename, "sha256": manifest.get("sha256")}:
        raise ValueError("Manifest does not match requested version")
    if not re.fullmatch(r"[0-9a-f]{64}", manifest["sha256"]):
        raise ValueError("Invalid SHA256 digest")
    if {entry.name for entry in directory.iterdir()} != {filename, "SHA256SUMS"}:
        raise ValueError("Expected only the wheel and SHA256SUMS")
    wheel = directory / filename
    digest = hashlib.sha256(wheel.read_bytes()).hexdigest()
    if digest != manifest["sha256"]:
        raise ValueError("Wheel digest does not match reviewed manifest")
    if (directory / "SHA256SUMS").read_text().strip() != f"{digest}  {filename}":
        raise ValueError("Checksum file does not match wheel")
    dist_info = f"mcs_valuation_sdk-{version}.dist-info/"
    with zipfile.ZipFile(wheel) as archive:
        names = archive.namelist()
        if len(names) != len(set(names)):
            raise ValueError("Duplicate archive entries")
        for name in names:
            if not name.startswith(("mcs_valuation/", dist_info)) or ".." in Path(name).parts:
                raise ValueError("Unexpected archive path")
            if {"tests", "tools", "contracts", ".github", "__pycache__"}.intersection(Path(name).parts):
                raise ValueError("Development files found in archive")
        metadata = BytesParser().parsebytes(archive.read(dist_info + "METADATA"))
        if metadata["Name"] != "mcs-valuation-sdk" or metadata["Version"] != version:
            raise ValueError("Package metadata does not match release")
        if metadata["License-Expression"] != "MIT":
            raise ValueError("Unexpected license")
    return wheel


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("version")
    parser.add_argument("manifest", type=Path)
    parser.add_argument("directory", type=Path)
    args = parser.parse_args()
    print(verify(args.directory, json.loads(args.manifest.read_text()), args.version))
