import os
from dotenv import load_dotenv
import argparse

parser = argparse.ArgumentParser(description="Chatbot")
parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
parser.add_argument("user_prompt", type=str, help="User prompt")
args = parser.parse_args()

# Now we can access `args.user_prompt`


load_dotenv()
api_key = os.environ.get("OPENROUTER_API_KEY")
if api_key is None:
    raise RuntimeError("api key is absent")

from openai import OpenAI



messages = [
    {"role": "user", "content": args.user_prompt},
]

client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=api_key,
)

response = client.chat.completions.create(
    model="openrouter/free",
    messages=messages,
)


if response.usage is not None:
    prompt_tokens = response.usage.prompt_tokens
    response_tokens = response.usage.completion_tokens
else:
    raise RuntimeError("failed API request")

if args.verbose:
    print(f"User prompt: {args.user_prompt}")
    print(f"Prompt tokens: {prompt_tokens}")
    print(f"Response tokens: {response_tokens}")


print(response.choices[0].message.content)


def main():
    print("Hello from ai-agent!")


if __name__ == "__main__":
    main()
