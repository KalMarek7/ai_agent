import os

from google.genai import types

schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Reads and returns the content of a file located in the current working directory",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The path to the file to read.",
            ),
        },
    ),
)

MAX_CHARS = 10000


def get_file_content(working_directory, file_path):
    full_path = os.path.join(working_directory, file_path)

    if not os.path.abspath(full_path).startswith(os.path.abspath(working_directory)):
        """ print(
            f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
        ) """
        return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'

    if not os.path.isfile(full_path):
        # print(f'Error: File not found or is not a regular file: "{file_path}"')
        return f'Error: File not found or is not a regular file: "{file_path}"'

    try:
        with open(full_path, "r") as file:
            if len(file.read()) > MAX_CHARS:
                file.seek(0)
                file_content_string = file.read(MAX_CHARS)
                file_content_string += (
                    f"[...File '{file_path}' truncated at 10000 characters]"
                )
            else:
                file.seek(0)
                file_content_string = file.read()

            # print(file_content_string)
            return file_content_string

    except Exception as e:
        # print(f"Error: {e}")
        return f"Error: {e}"
