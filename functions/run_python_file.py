import os
import subprocess
from functions.config import TIMEOUT

def run_python_file(working_directory, file_path, args=[]):
    #Variable declaration
    absolute_working_dir = os.path.abspath(working_directory)
    target_file = os.path.abspath(os.path.join(absolute_working_dir, file_path))
    #Error out checks
    if not target_file.startswith(absolute_working_dir):
        return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
    if not os.path.isfile(target_file):
        return f'Error: File "{file_path}" not found.'
    if not target_file.endswith(".py"):
        return f'Error: "{file_path}" is not a Python file.'
    try:
        #Run the python file
        if len(args) == 0:
            cmd = ["python", file_path]
        else:
            cmd = ["python", file_path, *args]
        python = subprocess.run(cmd, timeout=TIMEOUT, cwd=absolute_working_dir, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)

        out_string = []
        if python.stdout:
            out_string.append(f'STDOUT: {python.stdout}')
        if python.stderr:
            out_string.append(f'STDERR: {python.stderr}')
        if python.returncode != 0:
            out_string.append(f'Process exited with code {python.returncode}')

        return "\n".join(out_string) if out_string else "No output produced."
    except Exception as e:
        return f"Error: executing Python file: {e}"