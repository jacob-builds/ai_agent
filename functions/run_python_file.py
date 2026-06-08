import os
import subprocess

def run_python_file(
    working_directory: str, file_path: str, args: list[str] | None = None
) -> str:
    try:
        # Absolute working directory
        working_dir_abs = os.path.abspath(working_directory)

        # Build + normalize target file path
        target_path = os.path.normpath(os.path.join(working_dir_abs, file_path))

        # Validate path is inside working_directory
        valid_target = os.path.commonpath([working_dir_abs, target_path]) == working_dir_abs
        if not valid_target:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'

        # Must exist and be a regular file
        if not os.path.isfile(target_path):
            return f'Error: "{file_path}" does not exist or is not a regular file'

        # Must be a Python file
        if not file_path.endswith(".py"):
            return f'Error: "{file_path}" is not a Python file'

        # Build command
        command = ["python", target_path]
        if args:
            command.extend(args)

        # Run subprocess
        result = subprocess.run(
            command,
            cwd=working_dir_abs,
            capture_output=True,
            text=True,
            timeout=30
        )

        # Build output
        output_lines = []

        if result.returncode != 0:
            output_lines.append(f"Process exited with code {result.returncode}")

        stdout = result.stdout.strip()
        stderr = result.stderr.strip()

        if not stdout and not stderr:
            output_lines.append("No output produced")
        else:
            if stdout:
                output_lines.append("STDOUT:")
                output_lines.append(stdout)
            if stderr:
                output_lines.append("STDERR:")
                output_lines.append(stderr)

        return "\n".join(output_lines)

    except Exception as e:
        return f"Error: executing Python file: {e}"

from google.genai import types

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Executes a Python file with optional arguments",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Python file to execute, relative to the working directory",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                description="Optional list of string arguments to pass to the Python file",
                items=types.Schema(type=types.Type.STRING),
            ),
        },
        required=["file_path"],
    ),
)



















