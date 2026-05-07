import sys
from typing import List

# Import the helper functions provided by the dependency nodes
from csv_parser import parse_csv
from json_writer import write_json

def main(args: List[str]) -> int:
    """
    CLI entry point that reads a CSV file, converts it to JSON, and writes the result.

    Parameters
    ----------
    args : List[str]
        Command‑line arguments where:
        args[0] – program name (ignored)
        args[1] – path to input CSV file
        args[2] – path to output JSON file

    Returns
    -------
    int
        Exit code 0 on success, non‑zero on failure.
    """
    # Must have at least three elements: program name, input CSV, output JSON
    if len(args) < 3:
        return 1

    input_path = args[1]
    output_path = args[2]

    try:
        # Parse the CSV file
        headers, rows = parse_csv(input_path)

        # Write the JSON output
        write_json(headers, rows, output_path)

        return 0
    except Exception:
        # Any error (file not found, parsing error, I/O error, etc.) results in a non‑zero exit code
        return 1