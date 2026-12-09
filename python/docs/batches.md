# Batch processing

The SDK supports JSON, ZIP and LZ4 batch input and output. Choose the format when
creating the batch and supply bytes in that format; the SDK does not compress or
convert the input for you. ZIP can contain multiple supported parcel input files.
The parcel count must describe the entire submission, including all ZIP entries.

See the [batch example](../examples/batch.py).

## Submit and retain the batch ID

1. Call `create_batch_job(input=CreateBatchProcessInput(...))`.
2. Retain `response.value.batch_id` before uploading or starting anything.
3. Call `upload(response.value, binary_stream)`.
4. Call `start_batch_job(batch_id=...)` once.
5. Call `wait(batch_id, timeout=600, interval=2)` and inspect the terminal state.
6. For a completed batch, download and inspect its results and diagnostics.

An accepted Start can remain `CREATED` while queued, then move through `STARTING`
and `RUNNING`. The wait helper handles those states. It returns `COMPLETE`, `ERROR`,
or `CANCELLED` for caller inspection. `COMPLETE` means processing ended, not that
every parcel succeeded. Rejected parcels can contribute to progress counts.

After a timeout or uncertain write outcome, inspect the same batch ID before
considering another action. Do not create a replacement batch or replay Start
automatically. The SDK does not retry writes for you.

## Cancel

Call `cancel_batch_job(batch_id=...)` to request server cancellation. HTTP 200
acknowledges the request. An active batch can remain `RUNNING` or `STARTING` until
the worker reaches a cancellation checkpoint and stops. Continue polling until
`CANCELLED`, `Completed=true`, and an end time are recorded. If completion wins,
Cancel returns HTTP 409 and the completed result remains available.

Cancelled output is abandoned. The API returns HTTP 400 with
`Cancelled batch output was abandoned.` when download access is requested.
Do not expect valid partial JSON, ZIP, or LZ4, or use cancelled output for valuation.
Progress is the last recorded snapshot, not an exact count of successful valuations.

Passing a local cancellation event to `wait`, `upload`, or `download`, or closing
your application, does not request server cancellation. `pause_batch_job()` is
exposed by the API, but the SDK does not provide a tested pause/resume workflow.

## Download and recovery

`download(batch_id, empty_directory)` obtains fresh signed URLs, streams bytes, and
returns file paths. Results and diagnostics are named `results.bin` and `errors.bin`;
decode the results according to the format selected at creation. The SDK does not
infer a format from the storage URL. ZIP/LZ4 decompression is your application's
responsibility.

Downloads validate byte ranges and stable object identity. Only complete files are
renamed into place. Failed transfers retain `.partial` files; use a new empty
directory for another attempt. There is no automatic transfer resume or retry.

`renew_upload_url(batch_id=..., input_output_file_format=...)` renews upload access
for an existing unstarted `CREATED` batch. It does not create or start a batch.
Use the original format and call it before requesting Start. Renewal does not
revoke previously issued URLs or make concurrent upload and Start safe.

An `ERROR` batch may have diagnostics but absent, empty, or partial results.
Inspect the batch status before attempting recovery or using any downloaded data.
