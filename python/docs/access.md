# Access and organization selection

For a service using a managed key, follow the [workload guide](../../workloads.md).
The setup below covers interactive users.

MCS Valuation uses [XTR Identity](https://github.com/XTR-Value-Services/XTR-Identity-SDK)
for authentication. Follow its Python desktop guidance for public/native client
registration, loopback redirect URIs, and interactive sign-in. Do not embed a
confidential-client secret in a desktop application.

Your MCS registration must authorize the Valuation resource, `urn:xtr:valuation-api`.
The requested scopes must be approved for your client and granted for each selected
organization. The signed-in user also needs the applicable organization membership,
permissions, and service entitlement.

| Use case | Valuation scopes |
| --- | --- |
| List profiles | `valuation.profiles.read` |
| Discover plugins and their schemas | `valuation.plugins.read` |
| Calculate with the convenience method | `valuation.read`, `valuation.calculate` |
| Read saved calculations | `valuation.read` |
| Replay a retained calculation | `valuation.calculations.replay` |
| Create, upload, start, cancel, poll, and download batches | `valuation.batch.read`, `valuation.batch.write` |
| Change profiles, configurations, or models | The corresponding write scope in the [API reference](api-reference.md) |

The [method and scope reference](api-reference.md) is authoritative for individual
operations. Request only the scopes your application needs. Requesting a scope
does not grant it, and a client grant does not override the user's permissions.

The Valuation SDK delegates authentication and token renewal to XTR Identity.
It does not implement a second authentication lifecycle. Normal API calls reuse
the connection and do not open a browser automatically.

Each Valuation client or view has an explicit organization ID. Switching one view
does not switch another. Pass IDs for resources owned by the selected organization;
knowing an ID does not authorize access to it.

You can supply an existing appropriately configured `xtr_identity.IdentityClient`
to `ValuationClient(identity, organization_id=...)`. Your application then owns
that identity's lifetime. A client created by `ValuationClient.connect()` owns its
identity and closes it on exit. Explicit `sign_out()` or `disconnect()` affects
all views sharing that connection; closing a view does not remotely revoke it.
