import os
import subprocess
from google.genai import types
schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="runs python file",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Path to the file to read, relative to the working directory",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                items=types.Schema(
                    type=types.Type.STRING,
                ),
                description="Optional list of arguments to pass to the script"
            ),
        },
        required=["file_path"],
    ),
)

def run_python_file(working_directory: str, file_path: str, args: list[str] | None = None) -> str:
    try:
        abs_working = os.path.abspath(working_directory)
        abs_target = os.path.abspath(os.path.join(working_directory, file_path))

        common = os.path.commonpath([abs_working, abs_target])

        if common != abs_working:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
    
        if not os.path.isfile(abs_target):
            return f'Error: "{file_path}" does not exist or is not a regular file'
    
        if not file_path.endswith(".py"):
            return f'Error: "{file_path}" is not a Python file'
    
        command = ["python", abs_target]
        if args is not None:
            command.extend(args)

        result = subprocess.run(command, cwd= abs_working, text=True, timeout=30, capture_output=True)

        parts = []

        if result.returncode != 0:
            parts.append(f"Process exited with code {result.returncode}")
    
        if result.stdout:
            parts.append(f"STDOUT: {result.stdout}")

        if result.stderr:
            parts.append(f"STDERR: {result.stderr}")

        if not result.stdout and not result.stderr:
            parts.append("No output produced")

        return "\n".join(parts)
    except Exception as e:
        return f"Error: executing Python file: {e}"