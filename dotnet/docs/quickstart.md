# Setup and examples

For unattended services, see [managed workloads](../../workloads.md).
The steps below cover interactive applications.

Use .NET 10 with current servicing updates. Obtain an approved MCS public client
registration, API scopes and organization grants. Use separate native, server,
and browser registrations. No client secret belongs in these applications.

Install the [published prerelease from NuGet](https://www.nuget.org/packages/MCS.Valuation/0.1.0-rc.1)
and the Identity package for your application:

```powershell
dotnet add package MCS.Valuation --version 0.1.0-rc.1
dotnet add package XTR.Identity.Desktop --version 0.1.0-rc.7
```

Substitute `XTR.Identity.BlazorServer` or `XTR.Identity.BlazorWebAssembly` for the
second command when appropriate. Restore these packages from NuGet.org; no local
candidate feed is required.

### Testing the RC8 integration

If you have the `MCS.Valuation` `0.1.0-rc.3` candidate, use version `0.1.0-rc.8`
of the corresponding XTR Identity platform package. To run the examples with
this pair, set `ValuationCandidateFeed` to the directory containing the candidate
NuGet package. For example, from that directory in PowerShell, run
`$env:ValuationCandidateFeed = (Get-Location).Path`. Return to the repository
root and run the example commands below. Use `Remove-Item Env:ValuationCandidateFeed`
to switch back to the published packages.

### Configure the connection

Configure the MCS Identity connection at startup with an additional resource:

```csharp
Options.AdditionalResources.Add(new IdentityResourceOptions
{
    Resource = ValuationClient.Resource,
    ApiBaseAddress = new Uri(ValuationClient.DefaultApiBaseAddress),
    Scopes = new[] { "valuation.plugins.read", "valuation.calculate" }
});
```

Choose explicit approved scopes for your application. Identity retains control of
login, consent, renewal and disconnect. Pass its existing `IIdentityTokenProvider`
and options to the SDK. For Desktop/Server, create two caller-owned transports
with `ValuationClient.CreateHttpClient()`. In WebAssembly, create two
`IdentityBrowserHttpClient` instances with `Timeout = Timeout.InfiniteTimeSpan`.
Use separate API/storage instances. The SDK applies a 120-second request deadline.

```csharp
ValuationClient Root = new ValuationClient(Options, Identity, ApiHttp, StorageHttp);
ValuationClient Client = Root.ForOrganization(OrganizationId);
CalculationResult<GetOnDemandOutput> Result = await Client.Calculations.CalculateAsync(
    ParcelJson, ProfileId, cancellationToken: CancellationToken);
```

`ForOrganization` returns an independent view sharing the connection and transports.
Register clients and connection services per Blazor Server circuit/scope, never as
singletons. Dispose owned transports when their application scope ends. Valuation
does not own or revoke the Identity connection.

## Run examples

All examples use package references. The shared configuration requests the example
flows' scopes, and must match the registration's approved scope set.

Desktop:

```powershell
$env:MCS_CLIENT_ID = 'your-approved-native-client'
dotnet run --project dotnet/examples/Desktop -- <organization-guid> <profile-id> input.json
```

Desktop uses the system browser with the registered IP-loopback callback
`http://127.0.0.1/callback`. Ctrl+C stops local operations.

Blazor Server:

```powershell
$env:XtrIdentity__ClientId = 'your-approved-server-client'
$env:ASPNETCORE_ENVIRONMENT = 'Development'
dotnet run --project dotnet/examples/BlazorServer --urls https://localhost:7444
```

Register `https://localhost:7444/customer-auth/callback` and the Identity SDK's
logout callback. The account link handles login and disconnect.

WebAssembly: set the public client ID in `examples/WebAssembly/wwwroot/appsettings.json`:

```powershell
dotnet run --project dotnet/examples/WebAssembly --urls https://localhost:7443
```

Register `https://localhost:7443/authentication/login-callback` and
`https://localhost:7443/authentication/logout-callback`; approve the exact HTTPS
origin for Identity, Valuation and storage. Trust your development HTTPS certificate.

The web examples support discovery, calculation/replay and explicit batch actions.
They limit uploads/downloads to 32 MiB to bound example memory use; the SDK's stream
interfaces do not impose this example limit. Large browser applications should
supply an appropriate streaming destination. After cancellation or failure,
inspect the existing batch ID before another write. Do not click Start twice.

Examples pin patched transitive dependencies. Keep your .NET runtime and Identity
dependencies serviced alongside the SDK.
