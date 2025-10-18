import os
import sys
from dotenv import load_dotenv
from google import genai

def main():
    #Combine array of arguments
    args = sys.argv[1:]
    #Error out if no args present
    if not args:
        print("AI Code Assistant")
        print('\nUsage: python main.py "your prompt here"')
        print('Example: python main.py "How do I build a calculator app?"')
        sys.exit(1)
    
    prompt = " ".join(args)
    
    #load API keys from env
    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")
    #Create AI client
    client = genai.Client(api_key=api_key)
    response = client.models.generate_content(
        model='gemini-2.0-flash-001', contents=prompt
    )
    
    print("Prompt tokens:", response.usage_metadata.prompt_token_count)
    print("Response tokens:", response.usage_metadata.candidates_token_count)
    print("Response")
    print(response.text)


if __name__ == "__main__":
    main()
