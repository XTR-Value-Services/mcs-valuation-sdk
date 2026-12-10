using MCS.Valuation;
using ValuationSample;
using XTR.Identity;
using XTR.Identity.Desktop;

if (args.Length < 2 || args.Contains("--help"))
{
    Console.WriteLine("Set MCS_CLIENT_ID. Usage: Desktop <organization-id> <profile-id> [input.json]");
    Console.WriteLine("Reads plugins/profiles and optionally calculates the supplied JSON. Login uses the system browser.");
    return;
}
XtrIdentityOptions Options = new XtrIdentityOptions();
SampleConfiguration.Configure(Options, Environment.GetEnvironmentVariable("MCS_CLIENT_ID")
    ?? throw new InvalidOperationException("Set MCS_CLIENT_ID to your approved public client ID."));
using DesktopAuthenticationClient Identity = new DesktopAuthenticationClient(Options);
using HttpClient Api = ValuationClient.CreateHttpClient();
using HttpClient Storage = ValuationClient.CreateHttpClient();
using CancellationTokenSource Cancellation = new CancellationTokenSource();
Console.CancelKeyPress += (_, Event) =>
{
    Event.Cancel = true;
    Cancellation.Cancel();
};
await Identity.LoginAsync(Cancellation.Token);
ValuationClient Client = new ValuationClient(Options, Identity, Api, Storage).ForOrganization(Guid.Parse(args[0]));
ApiResult<GetAllPluginNamesOutput> Plugins = await Client.Plugins.GetAllPluginNamesAsync(Cancellation.Token);
Console.WriteLine(Plugins.Value.ToJson());
Console.WriteLine((await Client.Profiles.GetOrganizationProfilesAsync(cancellationToken: Cancellation.Token)).Value.ToJson());
if (args.Length > 2)
{
    CalculationResult<GetOnDemandOutput> Result = await Client.Calculations.CalculateAsync(
        await File.ReadAllTextAsync(args[2], Cancellation.Token), long.Parse(args[1]), cancellationToken: Cancellation.Token);
    Console.WriteLine($"Execution: {Result.ExecutionId}; diagnostics: {Result.HasDiagnostics}");
    Console.WriteLine(Result.RawResult);
    Console.WriteLine(Result.RawDiagnostics);
}
