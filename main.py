import os
import argparse
from dotenv import load_dotenv
from google import genai
from google.genai import types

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

    # --- API call ---
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=messages
    )
    # --- usage metadata check ---
    usage = response.usage_metadata
    if usage is None:
        raise RuntimeError("No usage metadata returned — the API request may have failed.")

    # --- verbose output ---
    if args.verbose:
        print(f"User prompt: {args.user_prompt}")
        print(f"Prompt tokens: {usage.prompt_token_count}")
        print(f"Response tokens: {usage.candidates_token_count}")

    # --- always print the model's response ---
    print(response.text)


if __name__ == "__main__":
    main()
