# Types and integration behavior

Methods return `Task<ApiResult<T>>` with `Value`, `Status`, `Headers`, `RawBody` and
`ExecutionId`. Methods accept a final `CancellationToken`. Only content type,
retry-after, execution ID and credential-migration headers are retained.

Model property names preserve backend names, including domain acronyms. Every
model property uses `Optional<T>`: default is omitted, `IsSet` indicates presence,
and `Value` throws when omitted. Construct `new Optional<T?>(null)` for explicit
null. Implicit conversion accepts a present value. This preserves server defaults
and does not turn PUT requests into PATCH requests.

Use model `ToJson()` and static `FromJson()` methods. They use generated,
reflection-free codecs, reject duplicate/ambiguous fields and retain unknown
response fields in `ExtraFields`. Ordinary reflection-based serialization of a
model is not its wire format. No JSON serialization configuration is required.

Decimals remain JSON numbers. Untyped results use `JsonElement`, preserving their
original numeric representation. Measurement fields accept `Measurement(decimal)`
or `Measurement(string)`. Date/time values use `DateTimeOffset` and are sent in UTC.
Enums accept their supported numeric or string representation on reads and emit
their string name on writes. Unknown enum values are rejected.

`CalculateAsync` and `ReplayCalculationAsync` parse nested results and diagnostics.
They preserve `RawResult`, `RawDiagnostics`, and ambiguous/headerless diagnostic
lines in `UnparsedDiagnostics`. Successful HTTP status and completed processing
do not establish that every parcel is valid or that the valuation is acceptable.

A service can return HTTP 200 with diagnostics and an empty result. The calculation
helpers reject this with `ValuationResponseException`; its `Body` preserves the
complete response for diagnosis. Use the lower-level `GetOnDemandCalcAsync` or
`ReplayAsync` when you need the typed envelope even if no calculation result exists.

| Exception | Caller action |
| --- | --- |
| `ValuationApiException` | Inspect status, safe headers and body; handle permission, validation, conflict or service errors. |
| `ValuationResponseException` | Preserve safe context for an unexpected response shape. |
| `ValuationTransportException` | Inspect `OutcomeUnknown` and `BatchID`; reconcile writes before repeating them. |
| `ValuationBatchException` | Retain `BatchID`; inspect transfer/state failures and uncertain upload outcomes. |
| XTR Identity exceptions | Follow the Identity SDK's sign-in/connection handling. |

No automatic retries occur on 401, 409, 429, 5xx, or transport failure. Cancelling
an in-flight write can produce `OutcomeUnknown=true`; cancellation does not undo
server work. Polling checks its deadline between requests; an in-flight request
is bounded by the configured request timeout.

Exception messages omit response bodies, tokens and signed URLs. Raw bodies,
models, diagnostics, result files and signed links can contain sensitive data.
The SDK does not automatically log or write telemetry.

Request pagination explicitly. Use configuration mapping IDs returned by mapping
discovery; CSV file IDs are different. Model writes containing a series ID in both
route and body require them to match.
