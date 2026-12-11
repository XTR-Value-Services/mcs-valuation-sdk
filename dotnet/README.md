# MCS Valuation for .NET

One .NET 10 SDK supports **Desktop**, **Blazor Server**, and **Blazor WebAssembly**.
Use `MCS.Valuation` with the appropriate XTR Identity platform package. The current
`0.1.0-rc.1` candidate has passed valuation release acceptance and is prepared for
publication; it is not yet published.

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

The SDK depends on `XTR.Identity.Core` 0.1.0-rc.7. It does not contain login UI,
store tokens, or reference backend assemblies. Source and tests are maintained
privately; public distributions contain compiled binaries and vendor materials.

MIT licensed. See [license](../LICENSE) and [third-party notices](THIRD-PARTY-NOTICES.md).
