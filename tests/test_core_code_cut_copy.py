"""A turn record's cut copy of a command still matches the command sent after the data release's e-mail scrub
(sfe/core_code.py `calls_in_full`, 30 Nov 2026). Made-up record of the shape found in one released episode: the command
is longer than 300 characters and holds an e-mail address twice; the turn record cut it in the middle of the second
address, and the release then wrote the full addresses as <email> but left the cut fragment ("t@ex...") alone."""
from sfe import core_code as cc

FULL = ("python - <<'PY'\n" + "x = 1\n" * 40 + "repo.index.commit('init', author=git.Actor('T','t@example.com'), "
        "committer=git.Actor('T','t@example.com'))\nPY")


def _record(sent_command: str, recorded_command: str):
    messages = [{"role": "assistant", "tool_calls": [
        {"id": "a1", "function": {"name": "run_command", "arguments": '{"command": "ls"}'}},
        {"id": "a2", "function": {"name": "run_command", "arguments": __import__("json").dumps({"command": sent_command})}}]}]
    turns = [{"calls": [{"name": "run_command", "args": {"command": "ls"}},
                        {"name": "run_command", "args": {"command": recorded_command}}]}]
    return turns, messages


def test_cut_inside_an_address_matches_after_the_scrub():
    cut_at = FULL.index("t@example.com'))") + 3                      # the turn record's cut falls inside the second address
    assert len(FULL[:cut_at]) > 0
    recorded = FULL[:cut_at] + "..."
    recorded = recorded.replace("t@example.com", "<email>")          # the release scrubs the whole address, not the fragment
    sent = FULL.replace("t@example.com", "<email>")
    turns, messages = _record(sent, recorded)
    out = cc.calls_in_full(turns, messages)
    assert [c["args"]["command"] for c in out] == ["ls", sent]


def test_a_different_command_still_does_not_match():
    recorded = "echo something else entirely " + "y" * 300 + "..."
    turns, messages = _record(FULL.replace("t@example.com", "<email>"), recorded)
    try:
        cc.calls_in_full(turns, messages)
    except ValueError:
        return
    raise AssertionError("a recorded call with different text was matched")
