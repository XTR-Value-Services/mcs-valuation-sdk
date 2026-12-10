using MCS.Valuation;
using XTR.Identity;

namespace ValuationSample
{
    internal static class SampleConfiguration
    {
        internal static void Configure(XtrIdentityOptions options, string clientId)
        {
            options.Provider = IdentityProvider.MCS;
            options.ClientId = clientId;
            options.AdditionalResources.Add(new IdentityResourceOptions
            {
                Resource = ValuationClient.Resource,
                ApiBaseAddress = new Uri(ValuationClient.DefaultApiBaseAddress),
                Scopes = new[] { "valuation.plugins.read", "valuation.read", "valuation.profiles.read", "valuation.calculate", "valuation.calculations.replay", "valuation.batch.read", "valuation.batch.write" }
            });
        }
    }
}
