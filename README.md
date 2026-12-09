# MCS Valuation SDKs

Integrate MCS Valuation into your applications using supported SDKs. This
repository contains developer guides, examples, and package downloads for vendors.

| Language | Package | Current release | Documentation |
| --- | --- | --- | --- |
| Python | `mcs-valuation-sdk` | `0.1.0rc5` — prerelease | [Python guide](python/README.md) |

Additional language SDKs will appear here when available.

## Get started

1. Obtain an approved MCS public client registration and access to the organizations
   your application will use.
2. Install the package from [Releases](https://github.com/XTR-Value-Services/mcs-valuation-sdk/releases).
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
