# Python quickstart

Install the [Python package](../README.md) and complete [access setup](access.md).
Use an existing profile that belongs to your selected organization and input that
matches its plugin name and version.

```python
import os
from pathlib import Path
from mcs_valuation import ValuationClient

with ValuationClient.connect(
    os.environ["MCS_CLIENT_ID"],
    organization_id=os.environ["MCS_ORGANIZATION_ID"],
    scopes=("valuation.read", "valuation.calculate", "valuation.profiles.read"),
) as client:
    client.login()
    profiles = client.profiles.get_organization_profiles().value.profiles
    payload = Path("parcels.json").read_text(encoding="utf-8")
    calculation = client.calculations.calculate(
        payload, profile_id=int(os.environ["MCS_PROFILE_ID"])
    )
    print("Execution ID:", calculation.execution_id)
    print("Diagnostics present:", calculation.has_diagnostics)
    # Inspect calculation.result, diagnostics, and unparsed_diagnostics.
    # Compare returned parcel IDs with the IDs you submitted.
```

The environment variable names above are conventions for this example; the SDK
receives their values through method arguments. A client ID is not a client secret.

`connect()` configures the client. `login()` opens interactive sign-in through XTR
Identity. Select the organizations your application needs during consent. An
organization UUID supplied to the client does not itself grant access.

HTTP success is not a guarantee that every parcel was valued. See
[calculation results and diagnostics](calculations.md).

To keep the identity connection separate from organization selection, call
`available_organizations()` after login, present the eligible choices to the user,
and create a view with `client.for_organization(selected_id)`. Keep the owning
client open until all views have finished. Identity eligibility and Valuation
authorization are separate checks.
