# multi-agentic-system

Tiny playground for testing an agent that talks to **Codex CLI** via **MCP over stdio**.

## What it does
Running the module will ask Codex (via MCP) to create/overwrite exactly one file:

- `scratch/codex_mcp_hello.txt`
- with content exactly: `hello from codex mcp\n`

If everything works, the program prints a single line:

- `DONE`

## Prerequisites
- Python >= 3.14
- Node tooling providing `npx`
- Codex CLI runnable via: `npx -y codex mcp-server`

(If Codex needs authentication on your machine, make sure that’s set up first.)

## Run
```bash
cd /home/marek/PycharmProjects/multi-agentic-system

# if you use uv
uv sync

python -m multi_agentic_system.agent
```

## Tests
Unit tests run without Codex.

```bash
pytest
```

There is also an optional integration test that spawns `npx` and will auto-skip if `npx`
(or Codex auth/config) isn’t available.
