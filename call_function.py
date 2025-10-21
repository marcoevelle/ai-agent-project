from google.genai import types
from functions.config import WORKING_DIRECTORY

from functions.get_files_info import schema_get_files_info, get_files_info
from functions.get_file_content import schema_get_file_content, get_file_content
from functions.run_python_file import schema_run_python_file, run_python_file
from functions.write_file import schema_write_file, write_file


available_functions = types.Tool(
    function_declarations=[
        schema_get_files_info,
        schema_get_file_content,
        schema_run_python_file,
        schema_write_file,
    ]
)

def call_function(function_call_part, verbose=False):
    #Variable declaration
    function_name = function_call_part.name
    function_kwargs = function_call_part.args
    if(verbose):
        print(f"Calling function: {function_name}({function_kwargs})")
    else:
        print(f" - Calling function: {function_name}")
    #Functions dictionary
    functions = {
        "get_files_info" : get_files_info,
        "get_file_content" : get_file_content,
        "run_python_file" : run_python_file,
        "write_file" : write_file,
    }
    #Checking for missing key and returning if not found
    if not function_name in functions:
        return types.Content(
            role="tool",
            parts=[
                types.Part.from_function_response(
                    name=function_name,
                    response={"error": f"Unknown function: {function_name}"},
                )
            ],
        )

    #Append the working directory to the arguements passed from the agent
    function_kwargs["working_directory"] = WORKING_DIRECTORY
    #Run the function and pass the args to it
    function_results = functions[function_name](**function_kwargs)
    return types.Content(
        role="tool",
        parts=[
            types.Part.from_function_response(
                name=function_name,
                response={"result": function_results},
            )
        ],
    )