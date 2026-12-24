import os
from dotenv import load_dotenv
import argparse
from prompts import system_prompt
from call_functions import available_functions
from call_functions import call_function
import sys


load_dotenv()
api_key = os.environ.get("OPENROUTER_API_KEY")
if api_key is None:
    raise RuntimeError("api key is absent")

from openai import OpenAI


parser = argparse.ArgumentParser(description="Chatbot")
parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
parser.add_argument("user_prompt", type=str, help="User prompt")
args = parser.parse_args()


client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=api_key,
)

messages = [
    {"role": "system", "content": system_prompt},
    {"role": "user", "content": args.user_prompt},
]

response = client.chat.completions.create(
    model="openrouter/free",
    messages=messages,
    tools=available_functions,
)

def response_func():
    response = client.chat.completions.create(
        model="openrouter/free",
        messages=messages,
        tools=available_functions,
    )
    return response

for _ in range(20):
    response = response_func()

    if response.usage is not None:
        prompt_tokens = response.usage.prompt_tokens
        response_tokens = response.usage.completion_tokens
    else:
        raise RuntimeError("failed API request")

    if args.verbose:
        print(f"User prompt: {args.user_prompt}")
        print(f"Prompt tokens: {prompt_tokens}")
        print(f"Response tokens: {response_tokens}")

    message = response.choices[0].message
    messages.append(message)
    if message.tool_calls:
        for tool_call in message.tool_calls:
            result_message = call_function(tool_call)
            if not result_message["content"]:
                raise Exception("Empty result")
            if args.verbose:
                print(f"-> {result_message['content']}")
            messages.append(result_message)
    else:
        print(message.content)
        break

else:
    print("Exceeded the request's limit")
    sys.exit(1)




def main():
    print("Hello from ai-agent!")

if __name__ == "__main__":
    main()
