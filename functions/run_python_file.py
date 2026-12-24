import os
import subprocess

schema_run_python_file = {
    "type": "function",
    "function": {
        "name": "run_python_file",
        "description": "Runs a specified python file with optional arguments.",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "Path of the file to get the content from.",
                },
                "args": {
                    "type": "array",
                    "description": "Array of strings that represent the (optional) arguments to pass to the python file.",
                },
            },
            "required": ["file_path", "args"]
        },
    },
}

def run_python_file(
    working_directory: str, file_path: str, args: list[str] | None = None
) -> str:
    try:
        working_dir_abs = os.path.abspath(working_directory)
        target_file = os.path.normpath(os.path.join(working_dir_abs, file_path))
        
        valid_target_file = os.path.commonpath([working_dir_abs, target_file]) == working_dir_abs
        
        if not valid_target_file:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        if not os.path.isfile(target_file):
            return f'Error: "{file_path}" does not exist or is not a regular file'
        if not target_file.endswith(".py"):
            return f'Error: "{file_path}" is not a Python file'

        command = ["python", target_file]
        if args:
            command.extend(args)
        command_result = subprocess.run(command, cwd=working_directory, capture_output=True, text=True, timeout=30)

        output = ""
        if command_result.returncode != 0:
            output += f"Process exited with code {command_result.returncode}"
        if not command_result.stdout and not command_result.stderr:
            output += "No output produced"
        else:
            output += f"STDOUT: {command_result.stdout}\nSTDERR: {command_result.stderr}"
        return output

    except Exception as e:
        return f"Error: executing Python file: {e}"