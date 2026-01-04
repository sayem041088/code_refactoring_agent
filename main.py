import os
import argparse
from google import genai
from google.genai import types
from dotenv import load_dotenv

from prompts import system_prompt
from call_function import available_functions, call_function

# -------------------------
# Setup
# -------------------------
load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")

if api_key is None:
    raise ValueError("GEMINI_API_KEY not found in .env file")

parser = argparse.ArgumentParser(description="AI Agent")
parser.add_argument("content", type=str, help="User prompt")
parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
args = parser.parse_args()

client = genai.Client(api_key=api_key)

# -------------------------
# Conversation state
# -------------------------
messages = [
    types.Content(
        role="user",
        parts=[types.Part(text=args.content)],
    )
]

MAX_ITERATIONS = 20

# -------------------------
# Agent loop
# -------------------------
for step in range(MAX_ITERATIONS):
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=messages,
        config=types.GenerateContentConfig(
            tools=[available_functions],
            system_instruction=system_prompt,
        ),
    )

    if response.usage_metadata is None:
        raise RuntimeError("API call failed: usage_metadata is None")

    # -------------------------
    # Add model responses to history
    # -------------------------
    if not response.candidates:
        raise RuntimeError("No candidates returned by model")

    for candidate in response.candidates:
        if candidate.content:
            messages.append(candidate.content)

    # -------------------------
    # Extract function calls
    # -------------------------
    function_calls = []

    candidate = response.candidates[0]
    content = candidate.content

    for part in content.parts:
        if part.function_call is not None:
            function_calls.append(part.function_call)

    # -------------------------
    # If no function calls → FINAL ANSWER
    # -------------------------
    if not function_calls:
        print("\nFinal response:")
        print(response.text)
        break

    # -------------------------
    # Execute function calls
    # -------------------------
    function_results = []

    for function_call_obj in function_calls:
        function_call_result = call_function(
            function_call_obj,
            verbose=args.verbose,
        )

        # Validate tool response
        if not function_call_result.parts:
            raise RuntimeError("Tool response has no parts")

        part = function_call_result.parts[0]

        if part.function_response is None:
            raise RuntimeError("Missing function_response")

        if part.function_response.response is None:
            raise RuntimeError("Function response payload is None")

        function_results.append(part)

        if args.verbose:
            print(f"-> {part.function_response.response}")

    # -------------------------
    # Feed tool results back to model
    # -------------------------
    messages.append(
        types.Content(
            role="user",
            parts=function_results,
        )
    )

else:
    print(
        "\nError: maximum iterations reached without a final response."
    )
    raise SystemExit(1)
