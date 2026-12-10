# Batch processing

Create, upload, start, poll and download are separate operations. Persist the
returned `BatchID` before uploading or starting. Use `InputFileType.JSON`, `.ZIP`
or `.LZ4`, supplying bytes already encoded in that format and the total parcel
count across the entire submission. The SDK does not compress or decompress data.

```csharp
UploadBatchOutput Batch = (await Client.Batches.CreateBatchJobAsync(new CreateBatchProcessInput
{
    ProfileID = ProfileId,
    TotalParcels = ParcelCount,
    InputOutputFileFormat = InputFileType.JSON
})).Value;
long BatchID = Batch.BatchID.Value;
await Client.Batches.UploadAsync(Batch, InputStream);
await Client.Batches.StartBatchJobAsync(BatchID, sendReport: false);
ApiResult<GetBatchProgressOutput> Progress = await Client.Batches.WaitAsync(BatchID);
```

Inspect `COMPLETE`, `ERROR` or `CANCELLED`. Queued `CREATED`, `STARTING` and `RUNNING`
are handled by polling. COMPLETE means processing ended; inspect parcel identity,
completeness and diagnostics before accepting results.

`DownloadAsync(BatchID, BatchOutputKind.Results, Stream)` gets fresh metadata and
downloads unchanged bytes, returning false for absent output. Repeat with
`BatchOutputKind.Errors` for diagnostics. Streams remain caller-owned; discard
partial bytes after failure. Native/server applications can use
`DownloadToDirectoryAsync` with an empty directory: complete files become
`results.bin`/`errors.bin`; failures retain `.partial` files. There is no automatic
resume, transfer retry, or replacement batch creation.

Downloads validate byte ranges, length and stable ETags. Zero-length objects
require a successful HEAD confirming their existence and size. Uploads use block
PUTs followed by one commit. Expired links are rejected; `RenewUploadUrlAsync`
renews an existing unstarted CREATED batch using its original format. Renewal
does not revoke previously issued links.

`CancelBatchJobAsync` requests server cancellation. An acknowledgment does not mean
the worker has stopped: keep checking progress. Completion can win the race and
return conflict. Cancelled output is abandoned. Local cancellation tokens stop
local work and do not request server cancellation. `PauseBatchJobAsync` is marked
obsolete because it records a state marker without suspending worker execution.

## Browser transport configuration

Use a separate `IdentityBrowserHttpClient` for storage, without default headers.
Storage requests carry signed URLs, never Identity tokens, cookies or organization
headers. Both API and storage transports must reject redirects.

Approve exact application HTTPS origins on storage. Permit GET, HEAD and PUT;
allow Content-Type, Range and If-Match request headers; expose ETag, Content-Range
and Content-Length. The Valuation API must expose X-Valuation-Execution-Id,
Retry-After and X-XTR-Credential-Migration-Required as well as its existing headers.
Do not use wildcard credentialed origins or disable browser security.
