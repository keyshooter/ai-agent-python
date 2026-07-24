import os
import subprocess
from functions.path_validation import path_validation


schema_run_python_file = {
    "type": "function",
    "function": {
        "name": "run_python_file",
        "description": "Runs a Python file using the Python interpreter, the output is then capture and returned as text",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "Path in which the file exists",
                },
                "args": {
                    "type": "array",
                    "description": "List of additional arguments to pass to the Python script if required by it",
                    "items": "string",
                },
            },
            "required": [
                "file_path"
            ],
        },
    },
}


def run_python_file(
    working_directory: str, file_path: str, args: list[str] | None = None
) -> str:
    try:
        valid_target_file, target_file = path_validation(working_directory, file_path)

        if not valid_target_file:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'

        if not os.path.isfile(target_file):
            return f'Error: "{file_path}" does not exist or is not a regular file'

        if not target_file.endswith('.py'):
            return f'Error: "{file_path}" is not a Python file'

        command = ["python", target_file]

        if args and len(args) > 0:
            command.extend(args)

        cwd = os.path.abspath(working_directory)

        process_result = subprocess.run(command, cwd=cwd, capture_output=True, text=True, timeout=30)

        output_string = ""

        if process_result.returncode != 0:
            output_string += f"Process exited with code {process_result.returncode}\n"
        
        if not (process_result.stdout or process_result.stderr):
            output_string += "No output produced\n"
        else:
            if process_result.stdout:
                output_string += f"STDOUT: {process_result.stdout}\n"
            if process_result.stderr:
                output_string += f"STDERR: {process_result.stderr}\n"
        
        return output_string
    except Exception as e:
        return f"Error: executing Python file: {e}"
