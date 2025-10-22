import os
import sys
from dotenv import load_dotenv
from google import genai
from google.genai import types

from prompts import system_prompt
from call_function import available_functions, call_function
from config import MAX_ITERS

def main():
    #Variable declaration
    args = []
    verbose = "--verbose" in sys.argv
    #Check for and remove any -- args
    for arg in sys.argv[1:]:
        if not arg.startswith("--"):
            args.append(arg)
    #Error out if no args present
    if not args:
        print("AI Code Assistant")
        print('\nUsage: python main.py "your prompt here \" [--verbose]')
        print('Example: python main.py "How do I build a calculator app?"')
        sys.exit(1)
    
    #Combine args for multiple prompts
    prompt = " ".join(args)

    if verbose:
        print(f"User prompt: {prompt}\n")
    
    #Create array for history
    history = [
        types.Content(role="user", parts=[types.Part(text=prompt)])
    ]

    #load API keys from env
    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")
    #Create AI client
    client = genai.Client(api_key=api_key)
    #Generate content, passint the client and chat history
    iters = 0
    while True:
        iters += 1
        if iters > MAX_ITERS:
            print(f"Maximum iterations ({MAX_ITERS}) reached.")
            sys.exit(1)

        try:
            final_response = generate_content(client, history, verbose)
            if final_response:
                print("Final response:")
                print(final_response)
                break
        except Exception as e:
            print(f"Error in generate_content: {e}")

def generate_content(client, messages, verbose):
    response = client.models.generate_content(
        model='gemini-2.0-flash-001',
        contents=messages,
        config=types.GenerateContentConfig(
            tools=[available_functions], system_instruction=system_prompt
        ),
    )
    
    #Print if verbose
    if verbose:
        print("Prompt tokens:", response.usage_metadata.prompt_token_count)
        print("Response tokens:", response.usage_metadata.candidates_token_count)
    print("Response:")

    if response.candidates:
        for candidate in response.candidates:
            function_call_content = candidate.content
            messages.append(function_call_content)
    
    if not response.function_calls:
        return response.text
    function_responses = []
    for function_call_part in response.function_calls:
        function_call_result = call_function(function_call_part, verbose)
        if not function_call_result.parts[0].function_response.response or not function_call_result.parts:
            raise Exception("empty function call result.")
        if verbose:
            print(f"-> {function_call_result.parts[0].function_response.response}")
        function_responses.append(function_call_result.parts[0])

    if not function_responses:
        raise Exception("No function responses generated, exiting.")
    
    messages.append(types.Content(role="user", parts=function_responses))
            


if __name__ == "__main__":
    main()
