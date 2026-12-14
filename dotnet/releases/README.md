# .NET releases

## Published prerelease 0.1.0-rc.3

Trusted services can use [managed workload keys](../../workloads.md) for
unattended calculations and batches. This version retains the Identity RC8
dependency. [NuGet](https://www.nuget.org/packages/MCS.Valuation/0.1.0-rc.3)
published the package on December 14, 2026. A .NET 10 consumer installed it
from NuGet.org with a fresh package cache and ran successfully. The installed
assembly matched the approved binary.

- [GitHub prerelease and package checksum](https://github.com/XTR-Value-Services/mcs-valuation-sdk/releases/tag/dotnet-v0.1.0-rc.3)
- [Successful NuGet publishing workflow](https://github.com/XTR-Value-Services/mcs-valuation-sdk/actions/runs/49368873844)
- [Release approval manifest](0.1.0-rc.3.json)

## Previous candidate 0.1.0-rc.2

This candidate upgrades `XTR.Identity.Core` to `0.1.0-rc.8`. Use the same
version of the Desktop, Blazor Server or Blazor WebAssembly identity package.
See the [release approval manifest](0.1.0-rc.2.json).

## Published prerelease: 0.1.0-rc.1

`MCS.Valuation 0.1.0-rc.1` was published on December 11, 2026 and is available on
[NuGet](https://www.nuget.org/packages/MCS.Valuation/0.1.0-rc.1).

```powershell
dotnet add package MCS.Valuation --version 0.1.0-rc.1
```

- [GitHub prerelease and package checksum](https://github.com/XTR-Value-Services/mcs-valuation-sdk/releases/tag/dotnet-v0.1.0-rc.1)
- [Successful NuGet publishing workflow](https://github.com/XTR-Value-Services/mcs-valuation-sdk/actions/runs/48863037364)
- [Release approval manifest](0.1.0-rc.1.json)

Installation was verified using NuGet.org as the only package source and an empty
package cache. A .NET 10 consumer built with zero warnings and errors and ran
successfully. The installed SDK assembly matched the tested release binary.

## Release approvals

Create `<version>.json` only after the exact candidate passes release acceptance.
It records the package filename, version and SHA256 plus boolean acceptance gates:
`windows`, `linux`, `desktop`, `server`, `webassembly`, `browser_storage`,
`cors_deployed`, and `package_audit`.

The publishing workflow checks every gate and the digest before registry upload.
Keep detailed reports, identifiers and live inputs private; this public manifest
contains only release approval and artifact identity. Never mark an unrun or
failed check as passed. Authentication and token-renewal testing belongs to the
XTR Identity SDKs, not this release acceptance.

An approval manifest records the tested candidate; publication is recorded
separately above after the publishing workflow and NuGet installation succeed.
