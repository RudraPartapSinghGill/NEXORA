# NEXORA — Development Roadmap

This document tracks completed development milestones and future directions for NEXORA.

The roadmap is evolutionary: each stage builds upon the existing implementation.

---

## V1 — Initial AI Agent <badge-placeholder></badge-placeholder>

**Status: Complete**

### Implemented

- Basic local LLM chat using Ollama.
- Qwen3 8B integration.
- Browser tool.
- Calculator tool.
- Initial tool-calling mechanism using a loop.
- Git initialization and version control.

---

## V2 — Tool-Calling Framework

**Status: Complete**

### Implemented

- Dedicated tool registry.
- Dynamic tool dispatch.
- ReAct-style iterative execution loop.
- Structured tool results.
- System prompt and tool-use instructions.
- Improved browser tool description.
- One-tool-at-a-time execution protocol.
- Improved debugging and execution flow.

---

## V3 — Python Execution Tool

**Status: Complete**

### Implemented

- Dedicated Python execution tool.
- Temporary Python script generation.
- Execution through a separate subprocess.
- Standard output capture.
- Error capture.
- Basic exception handling.
- Temporary files stored in the `sandbox/` directory.
- Git ignore rules for temporary sandbox files.

### Current Limitation

The subprocess is not a true security sandbox. Operating-system-level execution isolation remains a future improvement.

---

## V4 — Reliability and Execution Safety

**Status: Planned**

Potential improvements:

- Execution timeouts.
- Better error handling.
- Safer Python execution.
- Stronger tool argument validation.
- More reliable tool-call handling.
- Improved execution logging.

---

## V5 — Persistent Memory

**Status: Planned**

Potential improvements:

- Persistent conversation storage.
- Long-term memory.
- Context retrieval.
- Memory management and organization.

---

## V6 — Advanced Agent Capabilities

**Status: Planned**

Potential improvements:

- More capable multi-step task planning.
- Expanded tool ecosystem.
- Better task-state tracking.
- Improved observation and feedback loops.
- More reliable execution across multiple tools.

---

## Future Direction

The long-term objective is to evolve NEXORA into a capable local-first AI agent that can understand complex requests, plan actions, use tools, observe outcomes, and complete tasks reliably.

Future milestones will be based on actual implementation and testing rather than adding features for the sake of a larger roadmap.

---

*Roadmap status reflects the current development stage and may change as the project evolves.*