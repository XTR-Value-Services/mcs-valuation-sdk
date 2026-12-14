# MCS Valuation SDK for Python

Typed, synchronous access to MCS Valuation for desktop applications and other
Python integrations that use interactive sign-in.

**Current version:** `0.1.0rc6` (prerelease). Compatibility is verified on Windows
and Linux with Python 3.11, 3.12, and 3.13. The package requires Python 3.11 or later;
other versions and operating systems have not been verified for this release.

## Install

Create a virtual environment, then install the prerelease from PyPI:

```sh
python -m pip install "mcs-valuation-sdk==0.1.0rc6"
```

Pin the version above for reproducible integration testing. To request the latest
available release, including prereleases, use `python -m pip install --upgrade --pre mcs-valuation-sdk`.

The same wheel and its SHA256 checksum are also available from the
[Python release](https://github.com/XTR-Value-Services/mcs-valuation-sdk/releases/tag/python-v0.1.0rc6).

The published `0.1.0rc6` wheel requires `xtr-identity==0.1.0rc7`. The
`0.1.0rc8` candidate requires `xtr-identity==0.1.0rc8`. If you have the
candidate wheel, install it from its directory in a fresh virtual environment.

```sh
python -m pip install ./mcs_valuation_sdk-0.1.0rc8-py3-none-any.whl
```

Pip resolves XTR Identity and Requests from the configured package index.
You do not need .NET, a backend checkout, or database access.

For unattended jobs on a trusted host, see [workloads](../workloads.md).
The candidate provides `ValuationClient.connect_workload`.

## Interactive setup

You need an approved MCS public client ID, the required Valuation scopes, a grant
for each organization you will access, and the relevant user permissions and
service entitlement. Installing the package does not provision access.
See [access setup](https://github.com/XTR-Value-Services/mcs-valuation-sdk/blob/main/python/docs/access.md).

Start with the [quickstart](https://github.com/XTR-Value-Services/mcs-valuation-sdk/blob/main/python/docs/quickstart.md) and the runnable
[calculation](https://github.com/XTR-Value-Services/mcs-valuation-sdk/blob/main/python/examples/calculate.py) and [batch](https://github.com/XTR-Value-Services/mcs-valuation-sdk/blob/main/python/examples/batch.py) examples.

## What the package provides

- Typed request and response models for permitted Valuation API operations.
- Organization-specific client views that share an XTR Identity connection.
- On-demand calculations, saved calculation reads, and replay.
- JSON, ZIP, and LZ4 batch upload and download, polling, and cancellation.
- Decimal-preserving serialization and explicit diagnostic handling.

Network calls block. Use a worker thread when integrating with a desktop UI.
The SDK does not automatically retry writes or determine whether a valuation is
acceptable for your business purpose. Inspect parcel completeness and diagnostics.

## Guides

[Quickstart](https://github.com/XTR-Value-Services/mcs-valuation-sdk/blob/main/python/docs/quickstart.md) · [Access](https://github.com/XTR-Value-Services/mcs-valuation-sdk/blob/main/python/docs/access.md) ·
[Calculations](https://github.com/XTR-Value-Services/mcs-valuation-sdk/blob/main/python/docs/calculations.md) · [Batches](https://github.com/XTR-Value-Services/mcs-valuation-sdk/blob/main/python/docs/batches.md) ·
[Integration behavior](https://github.com/XTR-Value-Services/mcs-valuation-sdk/blob/main/python/docs/integration.md) · [API reference](https://github.com/XTR-Value-Services/mcs-valuation-sdk/blob/main/python/docs/api-reference.md)

Licensed under MIT. See the release's license and third-party notices.
