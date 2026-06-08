import os

MAX_CHARS = 10000  # or import from config.py if you created one

def get_file_content(working_directory: str, file_path: str) -> str:
    try:
        # Absolute working directory
        working_dir_abs = os.path.abspath(working_directory)

        # Build + normalize target file path
        target_path = os.path.normpath(os.path.join(working_dir_abs, file_path))

        # Validate path is inside working_directory
        valid_target = os.path.commonpath([working_dir_abs, target_path]) == working_dir_abs
        if not valid_target:
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'

        # Check if it's a regular file
        if not os.path.isfile(target_path):
            return f'Error: File not found or is not a regular file: "{file_path}"'

        # Read file with truncation
        with open(target_path, "r") as f:
            content = f.read(MAX_CHARS)
            # Check if file had more data
            if f.read(1):
                content += f'[...File "{file_path}" truncated at {MAX_CHARS} characters]'

        return content

    except Exception as e:
        return f"Error: {str(e)}"

from google.genai import types

schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Reads and returns the contents of a file relative to the working directory",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Path to the file to read, relative to the working directory",
            ),
        },
        required=["file_path"],
    ),
)



