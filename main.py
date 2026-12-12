import os
import sys
from dotenv import load_dotenv
from openai import OpenAI
import argparse
from prompts import system_prompt
from call_function import available_functions
import json
from call_function import call_function

def main():
    

    load_dotenv()
    api_key = os.environ.get("OPENROUTER_API_KEY")
    if not api_key :
        raise RuntimeError("api key is not found.")
    from openai import OpenAI

    client = OpenAI(
        base_url="https://openrouter.ai/api/v1",
        api_key=api_key,
    )

    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()
    
    messages = [{"role": "system", "content": system_prompt},{"role": "user", "content": args.user_prompt}]
    for _ in range(20):
        response = client.chat.completions.create(
        model="openrouter/free",
        messages = messages,
        tools=available_functions,)
        message = response.choices[0].message
        messages.append(message)
    
        if not response.usage:
            raise RuntimeError("Response usage is not found.")

        if args.verbose:
            print(f"User prompt: {args.user_prompt}")
            print(f"Prompt tokens: {response.usage.prompt_tokens}")
            print(f"Response tokens: {response.usage.completion_tokens}")
    
    
        if message.tool_calls:
            for tool_call in message.tool_calls:
                result_message = call_function(tool_call,args.verbose)
                messages.append(result_message)
                if not result_message["content"]:
                    raise Exception("function result is empty")
                if args.verbose:
                    print(f"-> {result_message['content']}")            
        else:
            print(response.choices[0].message.content)
            sys.exit(0)
    print("maximum number of iterations is reached")
    sys.exit(1)     


if __name__ == "__main__":
    main()
