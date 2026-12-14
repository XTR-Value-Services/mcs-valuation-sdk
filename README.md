# MCS Valuation SDKs

Integrate MCS Valuation into your applications using supported SDKs. This
repository contains developer guides, examples, and package downloads for vendors.

| Language | Package | Current release | Documentation |
| --- | --- | --- | --- |
| Python | `mcs-valuation-sdk` | `0.1.0rc6` — prerelease | [Python guide](python/README.md) |
| .NET | [MCS.Valuation](https://www.nuget.org/packages/MCS.Valuation/0.1.0-rc.1) | `0.1.0-rc.1` — prerelease | [.NET guide](dotnet/README.md) |

The [.NET SDK](dotnet/README.md) is available on NuGet and supports Desktop, Blazor
Server and WebAssembly with one package.

```powershell
dotnet add package MCS.Valuation --version 0.1.0-rc.1
```

Follow the [.NET quickstart](dotnet/docs/quickstart.md) to configure the appropriate
XTR Identity integration. See the [.NET release documentation](dotnet/releases/README.md)
for publication and verification details.

For trusted backends, the Python `0.1.0rc8` and .NET `0.1.0-rc.3` candidates
add [managed workload access](workloads.md) for unattended calculations and batches.

## Get started with interactive Python

1. Obtain an approved MCS public client registration and access to the organizations
   your application will use.
2. Install the Python prerelease with `python -m pip install "mcs-valuation-sdk==0.1.0rc6"`.
3. Follow the [Python quickstart](python/docs/quickstart.md), using your own client,
   organization, profile, and plugin-compatible parcel input.

The SDK supports plugin discovery, profiles, configuration, cost models, reference
data, calculations, saved calculations, replay, and batch processing. Your approved
scopes and organization permissions determine which operations you can use.

## Documentation

- [Installation and requirements](python/README.md)
- [Access and organization selection](python/docs/access.md)
- [Calculations, saved results, and replay](python/docs/calculations.md)
- [Batch upload, polling, cancellation, and downloads](python/docs/batches.md)
- [Types, errors, and integration behavior](python/docs/integration.md)
- [Method and scope reference](python/docs/api-reference.md)
- [Examples](python/examples)
- [Support](SUPPORT.md) and [security reporting](SECURITY.md)

## License

The SDK and these materials use the [MIT License](LICENSE), matching the XTR
Identity SDK. Dependency licenses are listed in [third-party notices](THIRD-PARTY-NOTICES.md).
The SDK license does not grant an MCS account, API scopes, organization access,
or service entitlement.
