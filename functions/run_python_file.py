import os
import subprocess

schema_run_python_file = {
    "type": "function",
    "function": {
        "name": "run_python_file",
        "description": "Runs a python file at a specified file path that is relative to the working directory with provided arguments",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "Path to the Python file to be executed",
                },
                "args": {
                    "type": "array",
                    "description": "Arguments passed to the Python script",
                    "items": {
                        "type": "string"
                    }
                }
            },
            "required": ["file_path"],
        },
    },
}



def run_python_file(working_directory: str, file_path: str, args: list[str] | None = None) -> str:
    try:
        working_dir_abs = os.path.abspath(working_directory)
        target_file_path = os.path.normpath(os.path.join(working_dir_abs, file_path))
        valid_target_file_path = os.path.commonpath([working_dir_abs, target_file_path]) == working_dir_abs
        if not valid_target_file_path:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        target_file_is_file = os.path.isfile(target_file_path)
        if not target_file_is_file:
            return f'Error: "{file_path}" does not exist or is not a regular file'
        end_with_py = file_path.endswith(".py")
        if not end_with_py:
            return f'Error: "{file_path}" is not a Python file'
        command = ["python", target_file_path]
        if args is not None:
            command.extend(args)
        run_functions = subprocess.run(command, cwd=working_dir_abs, capture_output=True, text=True, timeout=30)
        result = []
        if run_functions.returncode != 0:
            exited_with_no_zero = f"Process exited with code {run_functions.returncode}"
            result.append(exited_with_no_zero)
        if not run_functions.stdout and not run_functions.stderr:
            no_output_and_err = "No output produced"
            result.append(no_output_and_err)
        else:
            if run_functions.stdout:
                std_output = f"STDOUT:{run_functions.stdout}"
                result.append(std_output)
            if run_functions.stderr:
                std_err = f"STDERR:{run_functions.stderr}"
                result.append(std_err)
        final_result = " ".join(result)
        return final_result
    except Exception as e:
        return f"Error: {str(e)}"
