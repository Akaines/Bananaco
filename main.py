import os
from dotenv import load_dotenv
import argparse
from google import genai
from prompts import system_prompt
from google.genai import types
from call_function import available_functions, call_function
import sys

def main():
    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()

    messages: list[types.Content] = [
        types.Content(role="user", parts=[types.Part(text=args.user_prompt)])
    ]

    if args.verbose:
        print(f"User prompt: {args.user_prompt}")

    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")
    if api_key is None:
        raise RuntimeError("Error API KEY")
    client = genai.Client(api_key=api_key)

    config=types.GenerateContentConfig(
    tools=[available_functions], system_instruction=system_prompt
)
    for _ in range(20):
        response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=messages,
        config=config
)
        if response.candidates:
            for candidate in response.candidates:
                if candidate.content:
                    messages.append(candidate.content)
                    
        metadata = response.usage_metadata
        if metadata is None:
            raise RuntimeError("Yeo you aint got no keys left fam :3c")

        if args.verbose:
            print(f"Prompt tokens: {metadata.prompt_token_count}")
            print(f"Response tokens: {metadata.candidates_token_count}")
        function_responses = []
        if response.function_calls:

            for function_call in response.function_calls:
                function_call_result = call_function(function_call, args.verbose)
                if (
                    not function_call_result.parts
                    or not function_call_result.parts[0].function_response
                    or not function_call_result.parts[0].function_response.response
                ):
                    raise RuntimeError("Oh no! The function response was empty or malformed.")
                function_responses.append(function_call_result.parts[0])
                if args.verbose:
                    print(f"-> {function_call_result.parts[0].function_response.response}")
            messages.append(types.Content(role="user", parts=function_responses))
        else:
            print("Response:")
            print(response.text)
            return
        
    print("Maxiumum iterations (20) reached")
    sys.exit(1)

if __name__ == "__main__":
    main()
