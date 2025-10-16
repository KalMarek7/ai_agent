import os
import subprocess

from google.genai import types

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Executes a specified Python file and returns stdout and stderr. Accepts optional 'args' param if provided",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The path to the Python file to be executed.",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                description="A list of string arguments to pass to the executed script. Optional",
                items=types.Schema(type=types.Type.STRING),
            ),
        },
    ),
)


def run_python_file(working_directory, file_path, args=[]):
    full_path = os.path.join(working_directory, file_path)

    if not os.path.abspath(full_path).startswith(os.path.abspath(working_directory)):
        # print(f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory')
        return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'

    if not file_path.endswith(".py"):
        # print(f'Error: "{file_path}" is not a Python file.')
        return f'Error: "{file_path}" is not a Python file.'

    if not os.path.exists(file_path):
        # print(f'Error: File "{file_path}" not found.')
        return f'Error: File "{file_path}" not found.'

    try:
        result = ""
        completed_process = subprocess.run(
            ["python", full_path, *args], capture_output=True, timeout=30
        )
        if not completed_process.stdout and not completed_process.stderr:
            # print("No output produced.")
            return "No output produced."
        result += (
            f"STDOUT: {completed_process.stdout}\nSTDERR: {completed_process.stderr}"
        )
        if completed_process.returncode != 0:
            result += f"Process exited with code {completed_process.returncode}"
        # print(result)
        return result
    except Exception as e:
        return f"Error: executing Python file: {e}"
        # print(f"Error: executing Python file: {e}")
