import os

schema_get_files_info = {
    "type": "function",
    "function": {
        "name": "get_files_info",
        "description": "Lists files in a specified directory relative to the working directory, providing file size and directory status",
        "parameters": {
            "type": "object",
            "properties": {
                "directory": {
                    "type": "string",
                    "description": "Directory path to list files from, relative to the working directory (default is the working directory itself)",
                },
            },
        },
    },
}


def get_files_info(working_directory: str, directory: str = ".") -> str:
    try:
        working_dir_abs = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(working_dir_abs, directory))
        valid_target_dir = os.path.commonpath([working_dir_abs, target_dir]) == working_dir_abs
        if not valid_target_dir:
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
        target_dir_isdir = os.path.isdir(target_dir)
        if not target_dir_isdir:
            return f'Error: "{directory}" is not a directory'
        result_list = []
        list_target_dir = os.listdir(target_dir)
        for name in list_target_dir:
            path_to_name = os.path.join(target_dir, name)
            size_name = os.path.getsize(path_to_name)
            name_isdir = os.path.isdir(path_to_name)
            result_list.append(f"- {name}: file_size={size_name} bytes, is_dir={name_isdir}")
        result = "\n".join(result_list)
        return result
    except Exception as e:
        return f"Error: {str(e)}"
