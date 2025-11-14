# python
import os

def write_file(working_directory, file_path, content):
    try:
        wd = os.path.abspath(working_directory)
        abs_path = os.path.abspath(os.path.join(wd, file_path))
        if not abs_path.startswith(wd):
            return f'Error: Cannot write "{file_path}" as it is outside the permitted working directory'
        parent = os.path.dirname(abs_path)
        os.makedirs(parent, exist_ok=True)
        with open(abs_path, "w", encoding="utf-8") as f:
            f.write(content)
        return f'Wrote "{file_path}"'
    except Exception as e:
        return f"Error: {e}"
