# MCS Valuation SDK for Python

Typed, synchronous access to MCS Valuation for desktop applications and other
Python integrations that use interactive sign-in.

**Current version:** `0.1.0rc5` (prerelease). Compatibility is verified on Windows
and Linux with Python 3.11, 3.12, and 3.13. The package requires Python 3.11 or later;
other versions and operating systems have not been verified for this release.

## Install

Create a virtual environment, then install the wheel:

```sh
python -m pip install "https://github.com/XTR-Value-Services/mcs-valuation-sdk/releases/download/python-v0.1.0rc5/mcs_valuation_sdk-0.1.0rc5-py3-none-any.whl"
```

Alternatively, download the wheel and `SHA256SUMS` from the
[Python release](https://github.com/XTR-Value-Services/mcs-valuation-sdk/releases/tag/python-v0.1.0rc5),
verify the checksum, and install the local wheel with `python -m pip install`.
The Valuation package is distributed through GitHub Releases; these instructions
do not assume it is published on PyPI.

Installation resolves `xtr-identity==0.1.0rc7` and Requests from the configured
Python package index. You do not need .NET, a backend checkout, or database access.

## Before making requests

You need an approved MCS public client ID, the required Valuation scopes, a grant
for each organization you will access, and the relevant user permissions and
service entitlement. Installing the package does not provision access.
See [access setup](docs/access.md).

Start with the [quickstart](docs/quickstart.md) and the runnable
[calculation](examples/calculate.py) and [batch](examples/batch.py) examples.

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

[Quickstart](docs/quickstart.md) · [Access](docs/access.md) ·
[Calculations](docs/calculations.md) · [Batches](docs/batches.md) ·
[Integration behavior](docs/integration.md) · [API reference](docs/api-reference.md)

Licensed under MIT. See the release's license and third-party notices.
