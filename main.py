import os
import sys

from dotenv import load_dotenv
from google import genai
from google.genai import types

from functions.call_function import call_function
from functions.get_file_content import schema_get_file_content
from functions.get_files_info import schema_get_files_info
from functions.run_python_file import schema_run_python_file
from functions.write_file import schema_write_file

system_prompt = """
You are a helpful AI coding agent.

When a user asks a question or makes a request, make a function call plan. You can perform the following operations:

- List files and directories
- Read file contents
- Execute Python files with optional arguments
- Write or overwrite files

All paths you provide should be relative to the working directory. You do not need to specify the working directory in your function calls as it is automatically injected for security reasons.
"""
available_functions = types.Tool(
    function_declarations=[
        schema_get_files_info,
        schema_get_file_content,
        schema_run_python_file,
        schema_write_file,
    ]
)

try:
    user_prompt = sys.argv[1]
except Exception:
    print(
        "Prompt not provided. Provide a prompt like so:\nuv run main.py 'What's the meaning of life'"
    )
    sys.exit(1)


load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")

messages = [
    types.Content(role="user", parts=[types.Part(text=user_prompt)]),
]
client = genai.Client(api_key=api_key)

for iteration in range(21):
    if iteration == 20:
        print("Max iterations reached")
        break

    response = client.models.generate_content(
        model="gemini-2.0-flash-001",
        contents=messages,
        config=types.GenerateContentConfig(
            system_instruction=system_prompt, tools=[available_functions]
        ),
    )
    if response.candidates:
        for i in response.candidates:
            if i.content:
                messages.append(i.content)

    if "--verbose" in sys.argv:
        if iteration == 0:
            print(f"User prompt: {user_prompt}")
        else:
            if messages[-1].parts:
                for p in messages[-1].parts:
                    if p.text:
                        print(p.text)
        if response.usage_metadata:
            print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
            print(f"Response tokens: {response.usage_metadata.candidates_token_count}")
        else:
            print("Response is None")

    if response.function_calls:
        for i in response.function_calls:
            # print(f"Calling function: {i.name}({i.args})")
            function_call_result = call_function(
                i, True if "--verbose" in sys.argv else False
            )
            if function_call_result.parts:
                if function_call_result.parts[0].function_response:
                    messages.append(
                        types.Content(parts=function_call_result.parts, role="user")
                    )
                    if "--verbose" in sys.argv:
                        print(
                            f"-> {function_call_result.parts[0].function_response.response}"
                        )
                else:
                    raise Exception(
                        "Error: function_call_result.parts[0].function_response is None or does not exist"
                    )
            else:
                raise Exception(
                    "Error: function_call_result.parts is None or does not exist"
                )
    else:
        if response.text:
            print(response.text)
            break
