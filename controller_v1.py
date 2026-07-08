from ollama import chat
from tools.calculator import calculator
from tools.browser import browser
from tool_registry import TOOL_REGISTRY
messages = []


def run():

    while True:

        user = input("You: ")

        if user.strip().lower() == "/bye":
            break

        messages.append(
            {
                "role": "user",
                "content": user
            }
        )

        response = chat(
            model="qwen3:8b",
            messages=messages,
            tools=[
                calculator,
                browser
            ]
        )
        messages.append(response.message)

        if response.message.tool_calls:
            for tool in response.message.tool_calls:
                tool_name = tool.function.name
                arguements = tool.function.arguments
                function = TOOL_REGISTRY[tool_name]
                result = function(**arguements)
        
        messages.append({
            "role": "tool",
            "tool_name": tool_name,
            "content": str(result)
        })

        response = chat(
            model="qwen3:8b",
            messages=messages,
            tools=[calculator, browser]
        )
        messages.append(response.message)

        print(response.message.content)