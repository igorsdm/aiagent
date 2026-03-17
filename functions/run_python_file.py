import os
import subprocess
from typing import List


def run_python_file(
    working_directory: str, file_path: str, args: List[str] | None = None
):
    try:
        working_dir_abs_path = os.path.abspath(working_directory)

        target_file = os.path.normpath(os.path.join(working_dir_abs_path, file_path))

        valid_target_file = (
            os.path.commonpath([working_dir_abs_path, target_file])
            == working_dir_abs_path
        )

        if not valid_target_file:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'

        if not os.path.isfile(target_file):
            return f'Error: "{file_path}" does not exist or is not a regular file'

        if not target_file.endswith(".py"):
            return f'Error: "{file_path}" is not a Python file'

        command = ["python", target_file]

        if args:
            command.extend(args)

        process = subprocess.run(command, capture_output=True, text=True, timeout=30)

        output = []

        if process.returncode != 0:
            output.append(f"Process exited with code {process.returncode}")
        if not process.stderr and process.stdout:
            output.append("No output produced")
        if process.stdout:
            output.append(f"STDOUT: {process.stdout}")
        if process.stderr:
            output.append(f"STDERR: {process.stderr}")

        return "\n".join(output)

    except Exception as e:
        return f"Error: executing Python file: {e}"
