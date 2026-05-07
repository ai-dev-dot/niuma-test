import json
from typing import List

def write_json(headers: List[str], rows: List[List[str]], output_path: str) -> None:
    """
    Write a JSON file containing an array of objects.
    Each object maps header names to the corresponding row values.

    Parameters
    ----------
    headers : List[str]
        Column names.
    rows : List[List[str]]
        Row data; each inner list has the same length as headers.
    output_path : str
        Path to the output JSON file.
    """
    # Build a list of dictionaries, each mapping a header to a row value
    data = [dict(zip(headers, row)) for row in rows]

    # Write the JSON array to the specified file
    with open(output_path, 'w', encoding='utf-8') as f:
        json.dump(data, f)