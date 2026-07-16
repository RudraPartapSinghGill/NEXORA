# Jarvis V3 Architecture

## Overview

User
↓
Controller
↓
LLM
↓
Tool Registry
↓
Python Tool
↓
LLM
↓
User

---

## Controller Flow

1. User enters a request.
2. Controller sends conversation to the LLM.
3. LLM may request one tool.
4. Controller executes that tool.
5. Tool returns structured data.
6. Controller sends the tool result back to the LLM.
7. Repeat until no more tool calls remain.
8. Return the final response.

---

## Tool Rules

Every tool must:

- Have a clear purpose.
- Accept only the arguments it needs.
- Never print.
- Return structured data.
- Never talk directly to the user.

---

## Tool Return Format

```python
{
    "success": True,
    "tool": "...",
    "action": "...",
    "data": {
        ...
    }
}
```

---

## Controller Rules

- The controller executes ONE tool call per reasoning step.
- The LLM must decide whether another tool is required.
- The controller never invents responses.

---

## System Prompt Rules

- Never hallucinate tool execution.
- Prefer actions over explanations.
- Use tools whenever they can complete the user's request.
- Continue until every requested action is complete.

---

## Tool Contract

Every Jarvis tool must:

- Have a clear single responsibility.
- Accept only the required arguments.
- Never print output.
- Return structured data.
- Be registered inside TOOL_REGISTRY.
- Be callable independently.
- Never communicate directly with the user.