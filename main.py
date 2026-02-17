import sys
import os
from dotenv import load_dotenv
from google import genai
from google.genai import types
import argparse
from prompts import system_prompt
from functions.call_function import available_functions, call_function


def generate_content(client, messages, verbose):
    res = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=messages,
        config=types.GenerateContentConfig(tools=[available_functions], system_instruction=system_prompt)
    )

    if res.usage_metadata is None:
        raise RuntimeError("No usage_metadata")

    if verbose:
        print("Prompt tokens: ", res.usage_metadata.prompt_token_count)

        print("Response tokens: ", res.usage_metadata.candidates_token_count)

    if res.candidates:
        for candidate in res.candidates:
            if candidate.content:
                messages.append(candidate.content)

    if not res.function_calls:
       return res.text

    results_list = []

    for function_call in res.function_calls:
        print(f"Calling function: {function_call.name}({function_call.args})")

        function_call_result = call_function(function_call=function_call)

        if len(function_call_result.parts) == 0:
            raise Exception("Empty parts list")

        response = function_call_result.parts[0].function_response

        if response is None:
            raise Exception("No function response object")

        if response.response is None:
            raise Exception('No function response')

        results_list.append(function_call_result.parts[0])

        if verbose:
            print(f"-> {function_call_result.parts[0].function_response.response}")

    messages.append(types.Content(role="user", parts=results_list))


def main():
    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")
    if api_key is None:
        raise Exception("API key not found")

    client = genai.Client(api_key=api_key)

    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()

    messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]

    if args.verbose:
        print(f"User prompt: ", args.user_prompt)

    for _ in range(20):
        final_response = generate_content(client, messages, args.verbose)
        if final_response:
            print("Final respnse:")
            print(final_response)
            return

    # max iterations reached
    print("Max iterations reached")
    sys.exit(1)

main()