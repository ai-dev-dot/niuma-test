import os

def list_directory(path: str) -> list:
    """Return a list of all file and subdirectory names in `path`.

    The returned list does not include '.' or '..'.
    The function does not modify the filesystem.
    """
    # Assume `path` is a valid directory as per the precondition.
    # Use os.listdir which returns a list of entries in the directory.
    return [name for name in os.listdir(path) if name not in ('.', '..')]