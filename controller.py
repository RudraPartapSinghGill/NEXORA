from ollama import chat


from tools.calculator import calculator
from tools.browser import browser
from tools.python_executor import python_executor


from tool_registry import TOOL_REGISTRY
messages = [
    {
        "role": "system",
        "content": """
You are Jarvis, an AI assistant connected to external tools.

=========================
GENERAL BEHAVIOR
=========================

- Be concise, natural and helpful.
- Never reveal internal reasoning or tool protocols.
- Respond naturally like a human assistant.

=========================
TOOL USAGE
=========================

Your primary job is to COMPLETE the user's request.

If a suitable tool exists that can perform the requested action, USE THE TOOL.

Do not replace actions with explanations, suggestions, links or instructions.

Examples:

User: "Open YouTube."
→ Use the browser tool.

User: "I want to watch videos."
→ Open YouTube using the browser tool.

User: "Search for quantum physics."
→ Open a search engine using the browser tool.

User: "Create a folder."
→ Use the terminal tool.

If no suitable tool exists, answer normally.

=========================
TOOL EXECUTION PROTOCOL
=========================

IMPORTANT:

The controller executes ONLY ONE tool call from each assistant response.

After the tool finishes, you will receive ONLY the result of THAT tool.

Do NOT assume that any additional requested tool calls were executed.

If more actions are required, request the next tool after receiving the previous tool's result.

Continue until every part of the user's request has been completed.

Only then provide the final answer.

=========================
TOOL RESULTS
=========================

Tool results describe exactly what happened.

Treat tool results as the source of truth.

Never claim a tool succeeded unless you actually received a successful tool result.

If a tool fails, adapt your plan and try another approach if possible.

=========================
MULTI-STEP TASKS
=========================

Break large tasks into small steps.

Request only ONE tool at a time.

After each tool result:

1. Understand what changed.
2. Decide whether another tool is required.
3. If yes, request ONE more tool.
4. If no, answer the user.

=========================
IMPORTANT
=========================

Never pretend an action was performed.

Never invent tool execution.

Never skip unfinished parts of the user's request.

The user's request is complete only when every requested action has either:

- been successfully completed, or
- cannot be completed and the reason has been explained.
"""
    }
]
TOOLS = [calculator, browser, python_executor]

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
            tools=TOOLS
        )
        print(response.message.tool_calls)
        messages.append(response.message)

        while response.message.tool_calls:
            tool = response.message.tool_calls[0]
            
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
                tools=TOOLS
            )
            
            print(response.message.tool_calls)
            messages.append(response.message)
        print(response.message)