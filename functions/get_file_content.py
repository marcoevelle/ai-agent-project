import os
from functions.config import MAX_CHARS

def get_file_content(working_directory, file_path):
    #Variable declaration
    absolute_working_dir = os.path.abspath(working_directory)
    target_file = os.path.abspath(os.path.join(absolute_working_dir, file_path))
    #Error out checks
    if not target_file.startswith(absolute_working_dir):
        return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
    if not os.path.isfile(target_file):
        return f'Error: File not found or is not a regular file: "{file_path}"'
    try:
        with open(target_file, "r") as f:
            file_string =  f.read(MAX_CHARS)
            if len(file_string) == MAX_CHARS:
                file_string += f'[...File "{file_path}" truncated at {MAX_CHARS} characters]'
            return file_string
    except Exception as e:
        return f"Error: {e}"