from google.genai import types
from functions.get_files_info import *
from functions.get_file_content import *
from functions.run_python_file import *
from functions.write_file_content import *


available_functions = types.Tool(
    function_declarations=[schema_get_files_info, schema_get_file_content, schema_run_python_file, schema_write_file],
)

def call_function(function_call, verbose=False):
    """
    Execute a function requested by the LLM and return a tool response.
    """

    # Defensive: ensure function name is always a string
    function_name = function_call.name or ""

    # Logging
    if verbose:
        print(f"Calling function: {function_name}({function_call.args})")
    else:
        print(f" - Calling function: {function_name}")

    # Map function names to actual callables
    function_map = {
        "get_files_info": get_files_info,
        "get_file_content": get_file_content,
        "run_python_file": run_python_file,
        "write_file": write_file,
    }

    # Unknown function requested
    if function_name not in function_map:
        return types.Content(
            role="tool",
            parts=[
                types.Part.from_function_response(
                    name=function_name,
                    response={"error": f"Unknown function: {function_name}"},
                )
            ],
        )

    # Make a shallow copy of args (or empty dict)
    args = dict(function_call.args) if function_call.args else {}

    # Inject sandboxed working directory
    args["working_directory"] = "./calculator"

    # Call the function
    try:
        function_result = function_map[function_name](**args)
    except Exception as e:
        function_result = f"Error while executing {function_name}: {e}"

    # Return tool response
    return types.Content(
        role="tool",
        parts=[
            types.Part.from_function_response(
                name=function_name,
                response={"result": function_result},
            )
        ],
    )


