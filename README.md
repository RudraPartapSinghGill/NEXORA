# NEXORA

### Beyond chat. Built to think, built to act.

NEXORA is a local-first AI assistant designed to go beyond conversational responses. It uses a locally running language model, a Python controller, and a modular tool system to interpret requests, execute actions, observe results, and continue working until a task is completed.

The project explores the foundations of autonomous AI agents through tool calling, iterative reasoning, and local execution.

## Current Features

- **Local Intelligence:** Runs Qwen3 8B through Ollama.
- **Browser Tool:** Opens websites through the system's default browser.
- **Calculator Tool:** Handles calculation requests through a dedicated tool.
- **Python Executor:** Executes generated Python code and captures output and errors.
- **Tool Registry:** Connects model-requested tool names to Python functions.
- **Iterative Tool Execution:** Uses a ReAct-style controller loop to process tool results and request further actions.
- **Conversation Context:** Maintains message history during the running session.

## Architecture

NEXORA follows a controller-based architecture.

```text
                 USER
                   |
                   v
               CONTROLLER
                   |
                   v
                QWEN3 8B
                   |
              Tool Request
                   |
                   v
              TOOL REGISTRY
             /      |       \
            v       v        v
         Browser Calculator Python
             \      |       /
              Tool Result
                   |
                   v
                 QWEN3
                   |
                   v
             FINAL RESPONSE
```

The controller manages communication between the language model and available tools. Tool results are returned to the model, allowing it to decide whether another action is required.

## Development Progress

| Version | Milestone | Status |
|---|---|---|
| V1 | Basic AI agent with browser and calculator tools | Complete |
| V2 | Tool registry and ReAct-style execution loop | Complete |
| V3 | Python execution tool | Complete |
| V4+ | Future improvements | Planned |

## Technology Stack

- Python
- Ollama
- Qwen3 8B
- Git and GitHub

## Project Structure

```text
NEXORA/
├── docs/
│   ├── architecture.md
│   └── roadmap.md
├── sandbox/
├── tools/
│   ├── browser.py
│   ├── calculator.py
│   └── python_executor.py
├── controller.py
├── main.py
├── tool_registry.py
└── .gitignore
```

## Getting Started

### Prerequisites

- Python
- Ollama
- Qwen3 8B model

### Installation

Clone the repository:

```bash
git clone https://github.com/RudraPartapSinghGill/NEXORA.git
cd NEXORA
```

Install the Python dependency:

```bash
pip install ollama
```

Pull the model:

```bash
ollama pull qwen3:8b
```

Start NEXORA:

```bash
python main.py
```

Make sure Ollama is installed and running before launching the application.

## Security Considerations

The current Python executor runs generated code in a separate process and stores temporary scripts in the `sandbox/` directory.

This is not a security sandbox. Executed code inherits the permissions of the operating-system user running NEXORA.

Do not use the current executor to run untrusted code.

## Documentation

- [Architecture](docs/architecture.md)
- [Development Roadmap](docs/roadmap.md)

---

**NEXORA is an evolving engineering project focused on exploring and building local-first autonomous AI agents.**