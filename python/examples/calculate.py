"""Calculate plugin-compatible parcel input using an organization-owned profile."""
import argparse
import os
from pathlib import Path
from mcs_valuation import ValuationClient, ValuationError
from mcs_valuation.serialization import dumps


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path, help="Plugin-compatible JSON input")
    parser.add_argument("--profile-id", type=int, required=True)
    parser.add_argument("--organization-id", required=True)
    parser.add_argument("--client-id", default=os.environ.get("MCS_CLIENT_ID"))
    parser.add_argument("--output", type=Path, help="New file for the parsed result")
    args = parser.parse_args()
    if not args.client_id:
        parser.error("Set MCS_CLIENT_ID or pass --client-id.")
    if args.output and args.output.exists():
        parser.error("Choose a new output file; existing files are not overwritten.")
    payload = args.input.read_text(encoding="utf-8-sig")
    try:
        with ValuationClient.connect(args.client_id, organization_id=args.organization_id,
                                     scopes=("valuation.read", "valuation.calculate")) as client:
            client.login()
            result = client.calculations.calculate(payload, profile_id=args.profile_id)
            print("Execution ID:", result.execution_id)
            print("Diagnostics present:", result.has_diagnostics)
            print("Parsed diagnostic rows:", len(result.diagnostics))
            print("Unparsed diagnostic lines:", len(result.unparsed_diagnostics))
            if args.output:
                with args.output.open("x", encoding="utf-8") as output:
                    output.write(dumps(result.result) + "\n")
            print("Inspect parcel completeness, values and diagnostics before accepting a valuation.")
    except ValuationError as error:
        print(str(error))
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
