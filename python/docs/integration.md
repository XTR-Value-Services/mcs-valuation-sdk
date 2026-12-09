# Types, errors, and integration behavior

## Typed responses and serialization

Methods return `ApiResult[T]` with `.value`, `.status`, `.headers`, and `.raw_body`.
Python fields use snake_case; serialization preserves the API's JSON names.
`UNSET` means omitted and differs from explicit `None`. Unknown response fields are
retained in `extra_fields`. Decimal values remain JSON numbers without a float
conversion. Measurement fields accept supported numeric or unit-bearing values.

Use timezone-aware datetimes. They are serialized in UTC. Naive datetimes retain
their wall time and are interpreted as UTC by the service.

## Errors and retries

| Error | Meaning and application action |
| --- | --- |
| `ApiError` | The API returned an HTTP error. Inspect `status`; handle access, validation, conflict, or service errors explicitly. |
| `ResponseError` | The response did not match the expected shape or could not be parsed. Preserve safe context for support. |
| `TransportError` | The request could not be completed. If `outcome_unknown` is true, reconcile the existing operation before submitting again. |
| `BatchError` | A batch transfer, polling, or validation operation failed. Retain `batch_id` and inspect `outcome_unknown`. |
| XTR Identity errors | Authentication errors propagate from `xtr-identity`; follow its documented handling. |

There is no automatic retry or write replay on 401, 409, 429, 5xx, or transport
failure. Exception messages omit credentials and response bodies, but `body`,
`raw_body`, model objects, diagnostics and signed URLs can contain sensitive data.
Redact them before sharing. The SDK does not automatically write telemetry or
diagnostic files.

## Profiles, configurations, and models

Use the typed input classes in each method signature. `UNSET` preserves omission;
it does not change a PUT into a PATCH. Construct complete edit requests when an
operation requires them. Names, effective dates, ownership and locked/frozen state
remain subject to service validation and your permissions.

Use the mapping identifier returned by the API for configuration mapping operations.
A configuration file ID and a mapping ID are not interchangeable. Where a model
write includes a series ID in both the URL and body, those IDs must match.

`improvement_models.get_factor_rates(...)` returns a response object; access its
rates through `response.value.factor_rates`.

## Pagination, timeouts, and UI applications

List methods use their documented limit/offset parameters. Request each page
explicitly; the SDK does not perform hidden, unbounded pagination.

Calls are synchronous. Run blocking work off your UI thread. Request timeout
defaults to 120 seconds and is configurable at client construction. Polling
deadlines are checked between requests; an in-flight request can run up to the
configured request timeout.

Storage transfers use signed HTTPS URLs on a separate transport. They do not send
the identity bearer token or organization headers to storage and do not follow
redirects. Supply trusted HTTPS service overrides only when explicitly required by
your MCS environment; never take service addresses from untrusted request input.
