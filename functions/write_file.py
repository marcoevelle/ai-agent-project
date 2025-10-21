import os
from google.genai import types

def write_file(working_directory, file_path, content):
    #Variable declaration
    absolute_working_dir = os.path.abspath(working_directory)
    target_destination = os.path.abspath(os.path.join(absolute_working_dir, file_path))
    #Error out checks
    if not target_destination.startswith(absolute_working_dir):
        return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
    if not os.path.exists(os.path.dirname(target_destination)):
        try:
            os.makedirs(os.path.dirname(target_destination), exist_ok=True)
        except Exception as e:
            return f"Error: creating directory: {e}"
    if os.path.exists(target_destination) and os.path.isdir(target_destination):
        return f'Error: "{file_path}" is a directory, not a file'
    try:
        with open(target_destination,"w") as f:
            f.write(content)
        return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
    except Exception as e:
        return f'Error: {e}'
    

schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Writes content to a file within the working directory. Creates the file if it doesn't exist.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Path to the file to write, relative to the working directory.",
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="Content to write to the file",
            ),
        },
        required=["file_path", "content"],
    ),
)