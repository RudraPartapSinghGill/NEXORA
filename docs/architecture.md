# NEXORA — Architecture

## 1. Overview

NEXORA uses a controller-based architecture in which a locally running language model interacts with external tools through a Python execution layer.

The controller manages the conversation, processes tool requests, dispatches functions, and returns execution results to the language model.

### High-Level Architecture

```text
                  USER
                    |
                    v
                CONTROLLER
                    |
                    v
                 QWEN3 8B
                    |
              Tool Call Request
                    |
                    v
               TOOL REGISTRY
              /      |       \
             v       v        v
          Browser Calculator Python
              \      |       /
               Tool Results
                    |
                    v
                  QWEN3
                    |
                    v
              FINAL RESPONSE
```

## 2. Core Components

### 2.1 Language Model

- Model: Qwen3 8B
- Runtime: Ollama
- Role: Interpret user requests and determine whether a tool is required.
- Produces normal responses or structured tool-call requests.

### 2.2 Controller

File: `controller.py`

The controller is the central orchestrator.

Responsibilities:

- Maintain conversation messages.
- Send messages and tool definitions to the language model.
- Detect tool-call requests.
- Select the requested tool.
- Execute the corresponding Python function.
- Return tool results to the model.
- Continue the execution loop until no further tool calls remain.

### 2.3 Tool Registry

File: `tool_registry.py`

The registry maps tool names to their corresponding Python functions.

Current registered tools:

- `calculator`
- `browser`
- `python_executor`

The controller uses this registry to dispatch model-requested tool calls.

### 2.4 Tools

Tools are independent Python functions responsible for performing specific actions.

| Tool | Responsibility |
|---|---|
| Browser | Opens a website |
| Calculator | Performs calculations |
| Python Executor | Executes generated Python code |

Tools return results to the controller rather than communicating directly with the user.

### 2.5 Entry Point

File: `main.py`

Imports and starts the controller's `run()` function.

## 3. Controller Execution Flow

1. The user enters a request.
2. The controller appends the request to conversation history.
3. The controller sends the conversation and available tool definitions to Qwen3.
4. The model produces either a normal response or a tool-call request.
5. If a tool is requested, the controller identifies its name and arguments.
6. The controller retrieves the corresponding function from the tool registry.
7. The selected tool executes and returns a result.
8. The controller appends the tool result to conversation history.
9. The model receives the updated conversation.
10. The process repeats until no further tool calls are requested.
11. The final model response is displayed to the user.

## 4. ReAct-Style Execution

NEXORA uses an iterative reasoning and action pattern.

```text
REASON
   |
   v
REQUEST TOOL
   |
   v
EXECUTE ACTION
   |
   v
OBSERVE RESULT
   |
   v
REASON AGAIN
   |
   v
MORE ACTIONS?
   |
  YES ------> Repeat
   |
   NO
   |
   v
FINAL RESPONSE
```

The controller currently executes one tool call from each assistant response before requesting the next model response.

## 5. Tool Contract

Every tool should:

- Have a clear and specific responsibility.
- Accept only the arguments it requires.
- Return structured results.
- Avoid communicating directly with the user.
- Be registered in `TOOL_REGISTRY`.
- Be independently callable.

Example result structure:

```python
{
    "success": True,
    "tool": "example_tool",
    "action": "example_action",
    "data": {}
}
```

Individual tools may return different structured fields depending on their purpose.

## 6. Python Execution

The Python executor:

1. Receives generated Python code.
2. Creates the `sandbox/` directory if necessary.
3. Writes the code to `sandbox/temp.py`.
4. Executes the script using `subprocess.run()`.
5. Captures standard output and standard error.
6. Returns execution results to the controller.

**Security limitation:** The `sandbox/` directory is only a storage location. The subprocess is not isolated from the operating system and inherits the permissions of the current user.

## 7. Current Limitations

- Conversation history is maintained in memory during the running session.
- Persistent memory is not implemented.
- Python execution does not have true OS-level isolation.
- Tool execution depends on the model generating valid tool requests.
- The current architecture is a foundational agent implementation, not a fully autonomous computer-control system.

## 8. Design Principle

NEXORA follows a modular approach:

- Keep the controller responsible for orchestration.
- Keep tools independent and purpose-specific.
- Keep tool registration separate from tool implementation.
- Use execution results as the source of truth.
- Add capabilities incrementally without unnecessarily complicating the architecture.