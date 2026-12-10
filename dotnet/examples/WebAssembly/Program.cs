using MCS.Valuation;
using Microsoft.AspNetCore.Components.WebAssembly.Hosting;
using ValuationSample;
using XTR.Identity;
using XTR.Identity.BlazorWebAssembly;

WebAssemblyHostBuilder Builder = WebAssemblyHostBuilder.CreateDefault(args);
Builder.RootComponents.Add<WebAssembly.App>("#app");
Builder.Services.AddXtrIdentity(Options => SampleConfiguration.Configure(Options,
    Builder.Configuration["XtrIdentity:ClientId"] ?? throw new InvalidOperationException("Configure XtrIdentity:ClientId in appsettings.json.")));
Builder.Services.AddScoped<SampleTransports>();
Builder.Services.AddScoped(Services => new ValuationClient(
    Services.GetRequiredService<XtrIdentityOptions>(), Services.GetRequiredService<IIdentityTokenProvider>(),
    Services.GetRequiredService<SampleTransports>().Api, Services.GetRequiredService<SampleTransports>().Storage));
await Builder.Build().RunAsync();

internal sealed class SampleTransports : IDisposable
{
    public HttpClient Api { get; } = new IdentityBrowserHttpClient { Timeout = Timeout.InfiniteTimeSpan };
    public HttpClient Storage { get; } = new IdentityBrowserHttpClient { Timeout = Timeout.InfiniteTimeSpan };

    public void Dispose()
    {
        Api.Dispose();
        Storage.Dispose();
    }
}
