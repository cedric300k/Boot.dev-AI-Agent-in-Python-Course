# AI Coding Agent

A command-line AI coding agent built with Python and the OpenAI-compatible OpenRouter API. The agent can inspect and modify files, run Python code, and use a calculator project to complete coding tasks.

(This is a toy/learning project for demonstration purposes based on Boot.dev's Build an AI Agent course.)

## Features

- Chat with a free OpenRouter model
- List and inspect files
- Read file contents
- Run Python files with optional arguments
- Write or overwrite files
- Restrict file operations to the `calculator` working directory
- Optionally print prompt and response token usage

## Requirements

- Python 3.13 or newer
- An OpenRouter API key
- [`uv`](https://docs.astral.sh/uv/) (recommended)

## Setup

Clone the repository and enter the project directory:

```bash
cd ai-agent
```

Install dependencies:

```bash
uv sync
```

Create a `.env` file in the project root:

```dotenv
OPENROUTER_API_KEY=your_openrouter_api_key
```

Do not commit `.env`; it is already excluded by `.gitignore`.

## Usage

Run the agent with a prompt:

```bash
uv run main.py "Calculate the area of a 12 by 8 rectangle"
```

The agent has access to these tools:

- `get_files_info` - list files and directories
- `get_file_content` - read a file
- `run_python_file` - execute a Python file
- `write_file` - create or overwrite a file

Add `--verbose` to show the prompt, token usage, and each tool call:

```bash
uv run main.py "Review the calculator project and fix any bugs" --verbose
```

## Project Structure

```text
.
├── main.py               # CLI entry point
├── call_function.py      # Tool-call dispatch
├── prompts.py            # System instructions
├── config.py             # Iteration and file-size limits
├── functions/            # Agent tool implementations
├── calculator/           # Permitted agent working directory
└── test_*.py             # Manual function tests
```

## Testing

Run the function test scripts individually:

```bash
uv run test_get_files_info.py
uv run test_get_file_content.py
uv run test_run_python_file.py
uv run test_write_file.py
```

## Security

All agent file operations are scoped to `./calculator`. Paths outside that directory are rejected, preventing tools from reading or modifying unrelated project files.

## Configuration

- `MAX_ITERATIONS` is set in `config.py` and limits the agent's tool-call loop
- `MAX_CHARS` is set in `config.py` and limits returned file content
- `OPENROUTER_API_KEY` must be provided through the environment or `.env` file
