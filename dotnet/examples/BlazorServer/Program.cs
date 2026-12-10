using MCS.Valuation;
using ValuationSample;
using XTR.Identity;
using XTR.Identity.BlazorServer;

WebApplicationBuilder Builder = WebApplication.CreateBuilder(args);
Builder.Services.AddRazorComponents().AddInteractiveServerComponents();
Builder.Services.AddXtrIdentity(Options => SampleConfiguration.Configure(Options,
    Builder.Configuration["XtrIdentity:ClientId"] ?? throw new InvalidOperationException("Set XtrIdentity__ClientId.")));
Builder.Services.AddScoped<SampleTransports>();
Builder.Services.AddScoped(Services => new ValuationClient(
    Services.GetRequiredService<XtrIdentityOptions>(), Services.GetRequiredService<IIdentityTokenProvider>(),
    Services.GetRequiredService<SampleTransports>().Api, Services.GetRequiredService<SampleTransports>().Storage));
WebApplication App = Builder.Build();
App.UseHttpsRedirection();
App.UseStaticFiles();
App.UseAuthentication();
App.UseAuthorization();
App.UseAntiforgery();
App.MapXtrIdentity();
App.MapRazorComponents<BlazorServer.Components.App>().AddInteractiveServerRenderMode();
App.Run();

internal sealed class SampleTransports : IDisposable
{
    public HttpClient Api { get; } = ValuationClient.CreateHttpClient();
    public HttpClient Storage { get; } = ValuationClient.CreateHttpClient();

    public void Dispose()
    {
        Api.Dispose();
        Storage.Dispose();
    }
}
