import os
from functions.path_validation import path_validation


schema_write_file = {
    "type": "function",
    "function": {
        "name": "write_file",
        "description": "Stores content in a file",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "Path for the file to write into",
                },
                "content": {
                    "type": "string",
                    "description": "The contents that will exists inside the file",
                },
            },
            "required": [
                "file_path",
                "content"
            ],
        },
    },
}


def write_file(working_directory: str, file_path: str, content: str) -> str:
    try:
        valid_target_dir, target_file = path_validation(working_directory, file_path)

        if not valid_target_dir:
            return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'

        if os.path.isdir(target_file):
            return f'Error: Cannot write to "{file_path}" as it is a directory'

        os.makedirs(os.path.dirname(target_file), exist_ok=True)

        with open(target_file, "w") as file:
            file.write(content)

        return f'Sucessfully wrote to "{file_path}" ({len(content)} characters written)'
    except Exception as e:
        return f"Error: {e}"
