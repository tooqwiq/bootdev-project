# python
import os
from config import MAX_CHARS

def get_file_content(working_directory, file_path):
    try:
        wd = os.path.abspath(working_directory)
        abs_path = os.path.abspath(os.path.join(wd, file_path))
        if not abs_path.startswith(wd):
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
        if not os.path.isfile(abs_path):
            return f'Error: File not found or is not a regular file: "{file_path}"'
        with open(abs_path, "r", encoding="utf-8", errors="replace") as f:
            data = f.read(MAX_CHARS + 1)
        if len(data) > MAX_CHARS:
            data = data[:MAX_CHARS] + f'[...File "{file_path}" truncated at {MAX_CHARS} characters]'
        return data
    except Exception as e:
        return f"Error: {e}"
