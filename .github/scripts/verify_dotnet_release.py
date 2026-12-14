"""Audit a NuGet candidate, or verify it against committed release approval.

Usage: verify_dotnet_release.py VERSION PACKAGE [MANIFEST]
No package is executed and no registry credentials are needed.
"""
from pathlib import Path
import hashlib
import json
import re
import sys
import xml.etree.ElementTree as ET
import zipfile


def verify(version, package, manifest=None):
    if not re.fullmatch(r"\d+\.\d+\.\d+-rc\.\d+", version):
        raise ValueError("Expected an explicit prerelease version")
    package = Path(package)
    digest = hashlib.sha256(package.read_bytes()).hexdigest()
    with zipfile.ZipFile(package) as archive:
        names = archive.namelist()
        if len(names) != len(set(names)):
            raise ValueError("Duplicate archive entries")
        required = {"MCS.Valuation.nuspec", "lib/net10.0/MCS.Valuation.dll", "README.md", "LICENSE", "THIRD-PARTY-NOTICES.md"}
        allowed = required | {"_rels/.rels", "[Content_Types].xml", "package/services/metadata/core-properties/nuget.psmdcp", ".signature.p7s"}
        if not required.issubset(names) or not set(names).issubset(allowed):
            raise ValueError("Unexpected or missing package contents")
        metadata = ET.fromstring(archive.read("MCS.Valuation.nuspec"))
        ns = {"n": metadata.tag.split("}")[0][1:]}
        def text(name):
            return metadata.findtext("n:metadata/n:" + name, namespaces=ns)
        if text("id") != "MCS.Valuation" or text("version") != version or text("license") != "MIT":
            raise ValueError("Package identity/license mismatch")
        dependencies = metadata.findall("n:metadata/n:dependencies/n:group/n:dependency", ns)
        identity_version = "[0.1.0-rc.7]" if version == "0.1.0-rc.1" else "[0.1.0-rc.8]"
        if [(item.get("id"), item.get("version")) for item in dependencies] != [("XTR.Identity.Core", identity_version)]:
            raise ValueError("Unexpected runtime dependency graph")
        assembly = archive.read("lib/net10.0/MCS.Valuation.dll")
        for private in (b"C:\\Repos\\", b"C:/Repos/", b"mcs-valuation-sdk-internal", b".pdb", b"client_secret"):
            if private in assembly or private.decode().encode("utf-16-le") in assembly:
                raise ValueError("Private path/source or credential marker in assembly")
    if manifest is not None:
        approved = json.loads(Path(manifest).read_text(encoding="utf-8"))
        if approved.get("version") != version or approved.get("sha256") != digest or approved.get("package") != package.name:
            raise ValueError("Release approval does not match the exact candidate")
        for gate in ("windows", "linux", "desktop", "server", "webassembly", "browser_storage", "cors_deployed", "package_audit"):
            if approved.get("acceptance", {}).get(gate) is not True:
                raise ValueError("Missing acceptance gate: " + gate)
    return {"package": package.name, "version": version, "sha256": digest, "package_audit": True}


if __name__ == "__main__":
    print(json.dumps(verify(*sys.argv[1:]), indent=2))
