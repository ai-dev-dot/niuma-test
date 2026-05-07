import csv

def parse_csv(filepath: str):
    """
    Parse a CSV file and return its headers and rows.

    Parameters
    ----------
    filepath : str
        Path to the CSV file.

    Returns
    -------
    tuple[list[str], list[list[str]]]
        A tuple (headers, rows) where headers is a list of column names
        and rows is a list of rows, each row being a list of string values.
        If a row contains fewer fields than the header, it is padded with
        empty strings to match the number of columns.
    """
    with open(filepath, newline='') as f:
        reader = csv.reader(f)
        headers = next(reader)  # first line is header
        rows = [row for row in reader]

    # Ensure every row has the same number of columns as the header
    num_cols = len(headers)
    for i, row in enumerate(rows):
        if len(row) < num_cols:
            rows[i] = row + [''] * (num_cols - len(row))
        elif len(row) > num_cols:
            rows[i] = row[:num_cols]

    return (headers, rows)