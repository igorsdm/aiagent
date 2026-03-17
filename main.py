import os
import argparse
import sys

from dotenv import load_dotenv
from google import genai
from google.genai import types

from functions.call_function import call_function
from functions.schemas.available_functions import available_functions

system_prompt = """
You are a helpful AI coding agent.

When a user asks a question or makes a request, make a function call plan. You can perform the following operations:

- List files and directories

All paths you provide should be relative to the working directory. You do not need to specify the working directory in your function calls as it is automatically injected for security reasons.
"""


def main():
    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")
    client = genai.Client(api_key=api_key)

    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()

    messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]

    config = types.GenerateContentConfig(
        tools=[available_functions], system_instruction=system_prompt
    )

    for i in range(20):
        generated_content_response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=messages,
            config=config,
        )

        if generated_content_response.candidates is not None and len(
            generated_content_response.candidates
        ):
            for candidate in generated_content_response.candidates:
                if candidate.content:
                    messages.append(candidate.content)

        if args.verbose and generated_content_response.usage_metadata:
            print(f"User prompt: {args.user_prompt}")
            print(
                f"Prompt tokens: {generated_content_response.usage_metadata.prompt_token_count}"
            )
            print(
                f"Response tokens: {generated_content_response.usage_metadata.candidates_token_count}"
            )

        if (
            generated_content_response.function_calls
            and len(generated_content_response.function_calls) > 0
        ):
            function_results = list()

            for function_call in generated_content_response.function_calls:
                call_function_result = call_function(function_call=function_call)

                if (
                    call_function_result.parts is None
                    or len(call_function_result.parts) == 0
                    or call_function_result.parts[0].function_response is None
                    or call_function_result.parts[0].function_response.response is None
                ):
                    raise Exception()

                function_results.append(call_function_result.parts[0])

                if args.verbose:
                    print(
                        f"-> {call_function_result.parts[0].function_response.response}"
                    )

            messages.append(types.Content(role="user", parts=function_results))

        elif i == 20:
            sys.exit(1)

        else:
            print(generated_content_response.text)
            break


if __name__ == "__main__":
    main()
