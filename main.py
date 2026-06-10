import os
import argparse
from dotenv import load_dotenv
from google import genai
from google.genai import types
from prompts import system_prompt
from call_function import available_functions, call_function

def main():
    # --- argparse setup ---
    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()

    # --- environment setup ---
    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")

    if api_key is None:
        raise RuntimeError(
            "GEMINI_API_KEY not found. Make sure you created a .env file and added GEMINI_API_KEY='your_key_here'."
        )

    # --- Gemini client ---

    client = genai.Client(api_key=api_key)

    # --- Build messages list ---
    messages: list[types.Content] = [
        types.Content(role="user", parts=[types.Part(text=args.user_prompt)])
    ]

    model_name = "gemini-2.5-flash"

    config = types.GenerateContentConfig(
        tools=[available_functions],
        system_instruction=system_prompt,
        temperature=0
    )

    function_results = []

    for _ in range(20):

        # --- API call ---
        try:
            response = client.models.generate_content(
                model=model_name,
                contents=messages,
                config=config
            )
        except Exception as e:
            print(f"Error: {e}")
            return

         # --- Add model candidates to message history ---
        if response.candidates:
            for cand in response.candidates:
                if cand.content:
                    messages.append(cand.content)

         # --- usage metadata check ---
            usage = response.usage_metadata
            if usage is None:
                raise RuntimeError("No usage metadata returned — the API request may have failed.")

        # --- verbose output ---
        if args.verbose:
            print(f"User prompt: {args.user_prompt}")
            print(f"Prompt tokens: {usage.prompt_token_count}")
            print(f"Response tokens: {usage.candidates_token_count}")

        # --- Handle function calls ---
        function_calls = response.function_calls

        if function_calls:
            function_results = []  # reset for this iteration
            for fc in response.function_calls:
                function_call_result = call_function(fc, verbose=args.verbose)

                # Validate structure
                if not function_call_result.parts:
                    raise RuntimeError("Function call returned no parts")

                fr = function_call_result.parts[0].function_response
                if fr is None:
                    raise RuntimeError("Function response missing")

                if fr.response is None:
                    raise RuntimeError("Function response had no data")

                function_results.append(function_call_result.parts[0])

                if args.verbose:
                    print(f"-> {fr.response}")

            # --- Add tool results to messages ---
            messages.append(
                types.Content(role="user", parts=function_results)
            )

            # Continue loop to let model react to tool results
            continue

        # --- No function calls: final answer ---
        print("Final response:")
        print(response.text)
        return

    # --- Loop ended without final answer ---
    print("Error: maximum iterations reached without a final response")
    exit(1)



if __name__ == "__main__":
    main()
