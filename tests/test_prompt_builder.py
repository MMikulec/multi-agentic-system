from multi_agentic_system.agent import HELLO_CONTENT, HELLO_FILE, build_hello_prompt


def test_build_hello_prompt_contains_path_and_content() -> None:
    prompt = build_hello_prompt()
    assert HELLO_FILE.as_posix() in prompt
    assert repr(HELLO_CONTENT) in prompt
    assert "Do not modify any other files" in prompt
