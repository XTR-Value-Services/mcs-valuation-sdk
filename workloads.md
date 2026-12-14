# Run calculations and batches with a workload key

Use a managed MCS workload key for scheduled jobs or backend services. The
[Python candidate](python/README.md) `0.1.0rc8` and the
[.NET candidate](dotnet/docs/quickstart.md#testing-the-rc8-integration)
`0.1.0-rc.3` include workload support through XTR Identity RC8. The SDK
authenticates the workload directly. No interactive client registration,
browser login or user consent flow is needed.

## Configure the service

- Grant the workload access to the target organization and its ValuationEngine
  license. Calculations require `valuationengine`. Use `batch` for the workload's
  own jobs. A workload with `batchadmin` can also manage batches.
- Inject `XTR_WORKLOAD_API_KEY` from a secret store. Keep it on a trusted host.
  Never embed it in a browser, distributed desktop app or source file. Keep
  credentials and signed storage URLs out of logs. Use the default API address
  or a fixed, trusted deployment address.
- Set `XTR_ORGANIZATION_ID` to the organization GUID and `MCS_PROFILE_ID` to
  an existing profile ID in that organization. Supply a UTF-8 `parcel.json`
  containing one parcel in the format expected by that profile.

Each example submits the same input twice, once on demand and once as a batch.
Run only the section you need. Both operations use the selected organization.
Workloads have no user mailbox, so leave batch email reports disabled.

## Python

```python
import os
from pathlib import Path

from mcs_valuation import ValuationClient
from mcs_valuation.models import CreateBatchProcessInput

profile_id = int(os.environ["MCS_PROFILE_ID"])
source = Path("parcel.json")

with ValuationClient.connect_workload(
    os.environ["XTR_WORKLOAD_API_KEY"],
    organization_id=os.environ["XTR_ORGANIZATION_ID"],
) as client:
    calculation = client.calculations.calculate(
        source.read_text(encoding="utf-8"), profile_id=profile_id, preferences={}
    )
    print("Calculation", calculation.execution_id)
    # Inspect calculation.result and calculation.raw_diagnostics.

    created = client.batches.create_batch_job(
        input=CreateBatchProcessInput(
            profile_id=profile_id, total_parcels=1,
            input_output_file_format="JSON", preferences={},
        )
    )
    batch_id = created.value.batch_id
    print("Batch", batch_id, flush=True)
    with source.open("rb") as stream:
        client.batches.upload(created.value, stream)
    client.batches.start_batch_job(batch_id=batch_id, send_report=False)
    progress = client.batches.wait(batch_id, timeout=900).value
    if progress.status != "COMPLETE" or progress.processed_parcels != 1:
        raise RuntimeError(f"Review batch {batch_id} before continuing")
    client.batches.download(batch_id, Path(f"batch-{batch_id}"))
```

## .NET 10

The application owns the storage HTTP client. Use a separate transport with
no default credentials for signed uploads and downloads.

```csharp
using System;
using System.Collections.Generic;
using System.IO;
using System.Net.Http;
using MCS.Valuation;

string ApiKey = Environment.GetEnvironmentVariable("XTR_WORKLOAD_API_KEY")
    ?? throw new InvalidOperationException("Missing workload key.");
Guid OrganizationID = Guid.Parse(Environment.GetEnvironmentVariable("XTR_ORGANIZATION_ID")!);
int ProfileID = int.Parse(Environment.GetEnvironmentVariable("MCS_PROFILE_ID")!);
using HttpClient Storage = ValuationClient.CreateHttpClient();
ValuationClient Client = ValuationClient.CreateWorkload(ApiKey, Storage).ForOrganization(OrganizationID);

string ParcelJson = await File.ReadAllTextAsync("parcel.json");
CalculationResult<GetOnDemandOutput> Calculation = await Client.Calculations.CalculateAsync(
    ParcelJson,
    ProfileID,
    new Dictionary<string, string>());
Console.WriteLine($"Calculation {Calculation.ExecutionId}");
// Inspect Calculation.Result and Calculation.RawDiagnostics.

ApiResult<UploadBatchOutput> Created = await Client.Batches.CreateBatchJobAsync(new CreateBatchProcessInput
{
    ProfileID = ProfileID,
    TotalParcels = 1,
    InputOutputFileFormat = InputFileType.JSON,
    Preferences = new Dictionary<string, string>()
});
long BatchID = Created.Value.BatchID.Value;
Console.WriteLine($"Batch {BatchID}");
using (FileStream Source = File.OpenRead("parcel.json"))
{
    await Client.Batches.UploadAsync(Created.Value, Source);
}

await Client.Batches.StartBatchJobAsync(BatchID, sendReport: false);
ApiResult<GetBatchProgressOutput> Progress = await Client.Batches.WaitAsync(BatchID, timeout: TimeSpan.FromMinutes(15));
if (Progress.Value.Status.Value != "COMPLETE" || Progress.Value.ProcessedParcels.Value != 1)
{
    throw new InvalidOperationException($"Review batch {BatchID} before continuing.");
}

await Client.Batches.DownloadToDirectoryAsync(BatchID, $"batch-{BatchID}");
```

## Check results and recover safely

Save the batch ID as soon as creation succeeds. If a request times out, check
the existing job before retrying a write. The examples allow 15 minutes for
polling. The default is 10 minutes. The .NET XTR Identity RC8 workload transport
also limits individual API requests to 30 seconds.

Check the returned parcel IDs and diagnostics before accepting the valuation.
A batch can reach `COMPLETE` with parcel errors. Inspect both the results and
the diagnostics in the downloaded directory.
