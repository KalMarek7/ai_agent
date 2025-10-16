import os

from google.genai import types

schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in the specified directory along with their sizes, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="The directory to list files from, relative to the working directory. If not provided, lists files in the working directory itself.",
            ),
        },
    ),
)


def get_files_info(working_directory, directory="."):
    full_path = os.path.join(working_directory, directory)

    if not os.path.abspath(full_path).startswith(os.path.abspath(working_directory)):
        """ print(
            f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
        ) """
        return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'

    if not os.path.isdir(os.path.abspath(full_path)):
        # print(f'Error: "{directory}" is not a directory')
        return f'Error: "{directory}" is not a directory'

    result = ""

    for i in os.listdir(os.path.abspath(full_path)):
        path = os.path.join(full_path, i)
        result += f"\n{i}: file_size={os.path.getsize(path)} bytes, is_dir={os.path.isdir(path)}"

    # print(result)
    return result
