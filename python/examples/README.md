# Python examples

Install the SDK first and use your own approved client, organization, profile and input.
Set `MCS_CLIENT_ID` in your environment, or pass `--client-id`.

```sh
python calculate.py parcels.json --profile-id YOUR_PROFILE_ID --organization-id YOUR_ORGANIZATION_UUID --output result.json
python batch.py parcels.zip --format ZIP --parcel-count YOUR_TOTAL_PARCEL_COUNT --profile-id YOUR_PROFILE_ID --organization-id YOUR_ORGANIZATION_UUID --output-directory batch-output
```

Run either script with `--help` for options. Input must already match the selected
plugin schema and file format. Keep the printed execution or batch ID. No example
automatically retries a write or considers a successful HTTP response sufficient
to accept a valuation.
