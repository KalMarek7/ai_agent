import os

from google.genai import types

schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Writes the provided string content to a specified file path.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The path to the file where the content will be written.",
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="The string content to write into the file.",
            ),
        },
    ),
)


def write_file(working_directory, file_path, content):
    full_path = os.path.join(working_directory, file_path)

    if not os.path.abspath(full_path).startswith(os.path.abspath(working_directory)):
        """ print(
            f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
        ) """
        return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'

    if not os.path.exists(file_path):
        try:
            os.makedirs(file_path)
        except Exception as e:
            # print(f"Error: {e}")
            return f"Error: {e}"

    try:
        with open(full_path, "w") as file:
            file.write(content)
            """ print(
                f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
            ) """
            return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
    except Exception as e:
        # print(f"Error: {e}")
        return f"Error: {e}"
