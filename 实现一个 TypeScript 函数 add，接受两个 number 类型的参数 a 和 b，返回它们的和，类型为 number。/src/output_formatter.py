def format_file_list(file_list: list) -> str:
    """Return a newline-separated list of filenames prefixed with 1‑based indices.

    The input list is not modified.
    """
    # Format each filename with its 1‑based index
    lines = [f"{i}. {name}" for i, name in enumerate(file_list, start=1)]
    # Join the lines with newline characters
    return "\n".join(lines)