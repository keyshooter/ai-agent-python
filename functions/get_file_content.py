import os
from config import MAX_CHARS
from functions.path_validation import path_validation


schema_get_file_content = {
    "type": "function",
    "function": {
        "name": "get_file_content",
        "description": "Read the contents inside of a file up to MAX_CHARS which is currently 10 000",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "Path in which the file exists",
                },
            },
            "required": [
                "file_path"
            ],
        },
    },
}


def get_file_content(working_directory: str, file_path: str) -> str:
    try:
        valid_target_dir, target_file = path_validation(working_directory, file_path)

        if not valid_target_dir:
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
        if not os.path.isfile(target_file):
            return f'Error: File not found or is not a regular file: "{file_path}"'

        file_content = ""

        with open(target_file, "r") as file:
            file_content = file.read(MAX_CHARS)

            if file.read(1):
                file_content += f'...File "{file_path}" truncated at {MAX_CHARS} characters'

        return file_content
    except Exception as e:
        return f"Error: {e}"
