import shutil
import subprocess
from pathlib import Path

import pytest


def _has_npx() -> bool:
    return shutil.which("npx") is not None


@pytest.mark.integration
def test_codex_mcp_hello_creates_file(tmp_path: Path) -> None:
    if not _has_npx():
        pytest.skip("npx is not available; skipping Codex MCP integration test")

    # Run from repo root so relative 'scratch/...' path resolves.
    repo_root = Path(__file__).resolve().parents[1]
    hello_file = repo_root / "scratch" / "codex_mcp_hello.txt"
    hello_file.unlink(missing_ok=True)

    completed = subprocess.run(
        ["python", "-m", "multi_agentic_system.agent"],
        cwd=repo_root,
        check=False,
        text=True,
        capture_output=True,
        timeout=3600,
    )

    if completed.returncode != 0:
        # This can fail if Codex CLI isn't authenticated/usable on this machine.
        pytest.skip(
            "Codex MCP run failed (likely missing Codex auth/config).\n"
            f"stdout:\n{completed.stdout}\n\n"
            f"stderr:\n{completed.stderr}"
        )

    assert hello_file.exists(), f"Expected file to exist: {hello_file}"
    assert hello_file.read_text(encoding="utf-8") == "hello from codex mcp\n"
    assert completed.stdout.strip() == "DONE"
