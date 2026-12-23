import os

schema_write_file = {
    "type": "function",
    "function": {
        "name": "write_file",
        "description": "Writes a file at a specified file path that is relative to the working directory with provided content. Also creates missing parent directories",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "Path to the file to be written",
                },
                "content": {
                    "type": "string",
                    "description": "Content to write the file"
                }
            },
            "required": ["file_path", "content"],
        },
    },
}


def write_file(working_directory: str, file_path: str, content: str) -> str:
    try:
        working_dir_abs = os.path.abspath(working_directory)
        target_file_path = os.path.normpath(os.path.join(working_dir_abs, file_path))
        valid_target_file_path = os.path.commonpath([working_dir_abs, target_file_path]) == working_dir_abs
        if not valid_target_file_path:
            return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
        file_path_isdir = os.path.isdir(target_file_path)
        if file_path_isdir:
            return f'Error: Cannot write to "{file_path}" as it is a directory'
        parents_dir = os.path.dirname(target_file_path)
        os.makedirs(parents_dir, exist_ok=True)
        with open(target_file_path, "w") as f:
            f.write(content)
            return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
    except Exception as e:
        return f"Error: {str(e)}"
