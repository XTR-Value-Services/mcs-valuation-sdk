# Calculations, saved results, and replay

## Input and profiles

A profile selects the plugin and valuation settings. Obtain a profile in your
organization, inspect the plugin's supported version, schema and preferences, and
submit parcel input matching that version. The SDK does not convert between plugin
schemas or perform valuation calculations locally.

`client.calculations.calculate(payload, profile_id=...)` accepts a dictionary, list,
or JSON string and returns a `CalculationResult`. It handles the API's nested JSON
result envelope. For full request control, use `get_on_demand_calc(input=OnDemandInput(...))`
and `parse_calculation(response)`.

## Accepting a result

Inspect the returned parcel IDs, values, `diagnostics`, `unparsed_diagnostics`, and
`has_diagnostics`. Keep `execution_id` for support and replay where available.
HTTP 200 alone does not establish calculation success.

An API response can contain diagnostics and an empty or unparseable result.
`parse_calculation()` raises `ResponseError` in that case. With the low-level method,
the typed response's `errors` field remains available for inspection. Raw responses
may contain customer information; do not put them in public issues or logs.

For MPC 2_0_0, on-demand input is validated as a whole document. Batch processing
can reject an individual parcel and continue with valid parcels. Do not assume
these two paths have identical partial-success behavior.

Diagnostics are pipe-delimited display records, not ordinary quoted CSV. The SDK
parses recognized rows and retains other lines in `unparsed_diagnostics`.
Inspect both. Quotes are literal; do not apply JSON/unicode unescaping to an entire
diagnostic row before splitting it. An empty parsed list does not establish that
there were no errors.

## Saved calculations

Use `client.persisted_calculations.list(limit=..., offset=..., only_mine=...)` and
`client.persisted_calculations.get(id=...)` with `valuation.read`.
Request subsequent pages explicitly. Saved results are organization-visible under
the current API policy; `only_mine` is a filter, not a privacy boundary.

## Replay

Use `client.calculations.replay_calculation(execution_id, payload)` with
`valuation.calculations.replay`. Replay requires an eligible retained execution
and its original input. It is distinct from retrieving a saved calculation.
Inspect replay results and diagnostics with the same care as a new calculation.
