import argparse
import os
import json
import sys

from dotenv import load_dotenv
from openai import OpenAI

from prompts import system_prompt
from call_function import available_functions, call_function


def make_agent_request(client, messages: list, tools: list):
    return client.chat.completions.create(
        model="openrouter/free",
        messages=messages,
        tools=tools,
    )


def main():
    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("user_prompt", type=str, help="User prompt to send to the chatbot")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()

    load_dotenv()
    api_key = os.environ.get('OPENROUTER_API_KEY')
    if api_key is None:
        raise RuntimeError("No API key found")

    
    messages = [
        { "role": "system", "content": system_prompt },
        { "role": "user", "content": args.user_prompt },
    ]

    client = OpenAI(
        base_url="https://openrouter.ai/api/v1",
        api_key=api_key,
    )

    for _ in range(20):
        response = make_agent_request(client, messages, available_functions)

        if response.usage is None:
            raise RuntimeError("Unable to contact agent, check parameters or internet and try again")

        if args.verbose:
            print(f"User prompt: {args.user_prompt}")
            print(f"Prompt tokens: {response.usage.prompt_tokens}")
            print(f"Response tokens: {response.usage.completion_tokens}")

        message = response.choices[0].message
        messages.append(message)

        if message.tool_calls:
            for tool_call in message.tool_calls:
                result_message = call_function(tool_call, args.verbose)
                if not result_message['content']:
                    raise Exception("content is empty")
                if args.verbose:
                    print(f"-> {result_message['content']}")
                messages.append(result_message)
        else:
            print("Final response:", message.content)
            return
    print("The agent could not solve the issue in 20 attempts")
    sys.exit(1)


if __name__ == "__main__":
    main()
