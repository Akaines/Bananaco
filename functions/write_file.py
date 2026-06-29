import os
from google.genai import types

schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="writing content to a file",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Path to the file to write, relative to the working directory",
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="text content to write to the file",
            ),
        },
        required=["file_path", "content"],
    ),
)


def write_file(working_directory: str, file_path: str, content: str) -> str:
    abs_working = os.path.abspath(working_directory)
    abs_target = os.path.abspath(os.path.join(working_directory, file_path))

    common = os.path.commonpath([abs_working, abs_target])
    if common != abs_working:
        return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
    
    if os.path.isdir(abs_target):
        return f'Error: Cannot write to "{file_path}" as it is a directory'
    

    try:
        parent = os.path.dirname(abs_target)
        os.makedirs(parent, exist_ok=True)
        with open(abs_target, "w") as f:
            f.write(content)
    except Exception as e:
        return f"Error: {e}"
    
    return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'

    