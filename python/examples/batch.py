"""Submit one batch without automatic retries. Retain the printed batch ID."""
import argparse
import os
from pathlib import Path
from mcs_valuation import ValuationClient, ValuationError
from mcs_valuation.models import CreateBatchProcessInput


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path, help="Already encoded JSON, ZIP or LZ4 input")
    parser.add_argument("--format", choices=("JSON", "ZIP", "LZ4"), default="JSON")
    parser.add_argument("--profile-id", type=int, required=True)
    parser.add_argument("--parcel-count", type=int, required=True)
    parser.add_argument("--organization-id", required=True)
    parser.add_argument("--client-id", default=os.environ.get("MCS_CLIENT_ID"))
    parser.add_argument("--output-directory", type=Path, required=True)
    parser.add_argument("--timeout", type=float, default=600)
    args = parser.parse_args()
    if not args.client_id:
        parser.error("Set MCS_CLIENT_ID or pass --client-id.")
    if args.parcel_count < 0 or args.timeout <= 0:
        parser.error("Parcel count must be nonnegative and timeout must be positive.")
    if args.output_directory.exists() and (not args.output_directory.is_dir() or any(args.output_directory.iterdir())):
        parser.error("Choose a new or empty output directory.")
    batch_id = None
    try:
        with args.input.open("rb") as source:
            with ValuationClient.connect(args.client_id, organization_id=args.organization_id,
                                         scopes=("valuation.batch.read", "valuation.batch.write")) as client:
                client.login()
                created = client.batches.create_batch_job(input=CreateBatchProcessInput(
                    profile_id=args.profile_id, total_parcels=args.parcel_count,
                    input_output_file_format=args.format))
                batch_id = created.value.batch_id
                print("Retain this batch ID:", batch_id, flush=True)
                client.batches.upload(created.value, source)
                client.batches.start_batch_job(batch_id=batch_id, send_report=False, simplified_output=False)
                progress = client.batches.wait(batch_id, timeout=args.timeout)
                print("Terminal state:", progress.value.status)
                if progress.value.status != "COMPLETE":
                    print("Results are not accepted. Inspect this batch; cancelled output is abandoned.")
                    return 1
                print(client.batches.download(batch_id, args.output_directory))
                print("Inspect result parcel IDs and diagnostics; COMPLETE does not guarantee every parcel succeeded.")
    except ValuationError as error:
        print(str(error))
        if batch_id is not None:
            print("Inspect the existing batch before retrying:", batch_id)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
