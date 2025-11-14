 # python
import os

def get_files_info(working_directory, dir_path):
    try:
        wd = os.path.abspath(working_directory)
        abs_path = os.path.abspath(os.path.join(wd, dir_path))
        if not abs_path.startswith(wd):
            return f'Error: Cannot read "{dir_path}" as it is outside the permitted working directory'
        if not os.path.isdir(abs_path):
            return f'Error: Directory not found or is not a directory: "{dir_path}"'
        items = []
        for name in os.listdir(abs_path):
            p = os.path.join(abs_path, name)
            t = "file" if os.path.isfile(p) else "dir" if os.path.isdir(p) else "other"
            items.append({"name": name, "type": t})
        return items
    except Exception as e:
        return f"Error: {e}"
