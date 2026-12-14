# MCS Valuation for .NET

One .NET 10 SDK supports **Desktop**, **Blazor Server**, and **Blazor WebAssembly**.
Use `MCS.Valuation` with the appropriate XTR Identity platform package. The current
`0.1.0-rc.1` prerelease is [published on NuGet](https://www.nuget.org/packages/MCS.Valuation/0.1.0-rc.1).

```powershell
dotnet add package MCS.Valuation --version 0.1.0-rc.1
```

Installation from NuGet.org into a fresh package cache, followed by building and
running a .NET 10 consumer, was verified on December 11, 2026. See the
[release documentation](releases/README.md).

| Application | Identity package | Example |
| --- | --- | --- |
| Desktop | `XTR.Identity.Desktop` | [Desktop](examples/Desktop) |
| Blazor Server | `XTR.Identity.BlazorServer` | [Blazor Server](examples/BlazorServer) |
| Blazor WebAssembly | `XTR.Identity.BlazorWebAssembly` | [WebAssembly](examples/WebAssembly) |

The shared SDK provides 97 permitted operations and 233 typed models: plugins,
organizations, profiles, configuration, structural/improvement models, reference
data, calculations, saved results, replay, and batches. Scopes, organization
grants, user permissions, and service entitlement determine actual access.

Start with [setup and examples](docs/quickstart.md), then read
[types and errors](docs/integration.md), [batch processing](docs/batches.md), and
the [method/scope reference](docs/api-reference.md).

The published SDK pins `XTR.Identity.Core` to `0.1.0-rc.7`. The `0.1.0-rc.3`
candidate pins Core to `0.1.0-rc.8`. Use the matching platform version as
described in the [quickstart](docs/quickstart.md).

For unattended jobs on a trusted backend, the candidate adds
[`ValuationClient.CreateWorkload`](../workloads.md). The package includes the
Core dependency, so a service can use it without a UI platform package.

XTR Identity handles login and token storage. The Valuation SDK has no
dependency on backend assemblies. Public packages contain compiled binaries
and vendor documentation.

MIT licensed. See [license](../LICENSE) and [third-party notices](THIRD-PARTY-NOTICES.md).
