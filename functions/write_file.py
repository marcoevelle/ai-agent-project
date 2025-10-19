import os

def write_file(working_directory, file_path, content):
    #Variable declaration
    absolute_working_dir = os.path.abspath(working_directory)
    target_destination = os.path.abspath(os.path.join(absolute_working_dir, file_path))
    #Error out checks
    if not target_destination.startswith(absolute_working_dir):
        return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
    try:
        if not os.path.exists(os.path.dirname(target_destination)):
            os.makedirs(os.path.dirname(target_destination))
        with open(target_destination,"w") as f:
            f.write(content)
        return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
    except Exception as e:
        return f'Error: {e}'