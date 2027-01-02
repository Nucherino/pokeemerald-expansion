# /// script
# requires-python = ">=3.10"
# dependencies = ["mcp>=2.3,<3", "pillow"]
# ///
"""Check that the gba MCP server works, the way Claude Code will use it.

Run from the repo root:  uv run tests/play/check_server.py
Two mGBA windows at a time, for under a minute.

This is the *client* side of MCP: it starts mcp_server.py as a child process,
then sends it the same JSON-RPC messages Claude Code sends (initialize,
tools/list, tools/call), through the official SDK's ClientSession.
"""

import asyncio
import contextlib
import json
import os
import shlex
import signal
import socket
import subprocess
import sys
import tempfile
import threading
import time
from pathlib import Path

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

REPO = Path(__file__).resolve().parents[2]
sys.path.append(str(REPO / "agents" / "players"))
sys.path.append(str(REPO / "agents" / "mcp"))
import mcp_server as gba
import playthrough
EXPECTED_TOOLS = {"start", "press", "wait", "screenshot", "party", "status", "read_memory",
                  "save_state", "load_state", "stop", "list_emulators",
                  # play_tools.py, checked by check_play.py:
                  "state", "look", "go", "walk_to", "steps", "interact", "advance", "battle", "keys", "heal", "buy", "save",
                  "use_item", "train", "lead", "sweep", "catch", "bug", "answer", "fly", "pc", "type_chart", "todo", "note", "notes"}


async def call(session: ClientSession, tool: str, **arguments):
    """Call one tool and fail loudly if the server reports an error."""
    result = await session.call_tool(tool, arguments)
    if result.is_error:
        sys.exit(f"{tool} failed: {result.content[0].text}")
    return result.content  # a list of text and image pieces


def text(content) -> str:
    return content[0].text


def kill_emulators(*names: str) -> None:
    """Kill whatever still plays on these run folders: a case that failed leaves no emulator behind."""
    for name in names:
        for pid in gba.emulators_on(gba.RUNS / name / "game.gba"):
            with contextlib.suppress(ProcessLookupError):
                os.kill(pid, signal.SIGKILL)


async def two_starts_on_one_port() -> None:
    """Two starts given one port number both come up, on ports of their own (TLS-328)."""
    free_port = gba.free_port

    def hand_out(*first: int) -> None:  # free_port() gives these numbers first, then the system's
        numbers = list(first)
        gba.free_port = lambda: numbers.pop() if numbers else free_port()

    # Another process's emulator has the port: a listener stands in for it, and hangs up on whoever connects.
    callers = []
    with socket.create_server(("127.0.0.1", 0)) as other:
        def hang_up() -> None:
            try:
                while True:
                    connection = other.accept()[0]
                    callers.append(connection.getpeername())
                    connection.close()
            except OSError:
                pass  # the listener is closed
        threading.Thread(target=hang_up, daemon=True).start()
        taken = other.getsockname()[1]
        hand_out(taken)
        emulator = await asyncio.to_thread(gba.launch, "check-c", None)
        assert emulator.connection.getpeername()[1] != taken and not callers, f"connected to another's port {taken}"
        assert f"port {taken} was in use" in (emulator.folder / "ports.log").read_text(), "the clash left no trace"
        emulator.close()
        other.shutdown(socket.SHUT_RDWR)
    print("a port another process listens on: a new one is taken: ok")

    # Two starts of this process at the same moment.
    taken = free_port()
    hand_out(taken, taken)
    starts = [asyncio.create_task(asyncio.to_thread(gba.launch, name, None)) for name in ("check-c", "check-d")]
    if (await asyncio.wait(starts, timeout=60))[1]:  # one talks to the other's emulator: end both, so it stops waiting
        kill_emulators("check-c", "check-d")
    pair = await asyncio.gather(*starts)
    gba.free_port = free_port
    ports = [emulator.connection.getpeername()[1] for emulator in pair]
    assert len(set(ports)) == 2, f"two starts on one port: {ports}"
    for emulator in pair:
        emulator.command("ping")
        emulator.close()
    print("two starts handed the same port come up on different ports: ok")


async def a_start_through_a_wrapper() -> None:
    """A wrapper script that does not exec: the emulator that listens is below the process that was started."""
    real = gba.MGBA
    with tempfile.TemporaryDirectory() as folder:
        wrapper = Path(folder) / "mgba-wrapper"  # a shell below this one, and the emulator below that
        wrapper.write_text("#!/bin/sh\n"
                           f"""sh -c '"$0" "$@" & wait $!' {shlex.quote(str(real))} "$@" &\n"""
                           "wait $!\n")
        wrapper.chmod(0o755)
        gba.MGBA = wrapper
        try:
            emulator = await asyncio.to_thread(gba.launch, "check-c", None)
            running = gba.emulators_on(emulator.folder / "game.gba")
            assert len(running) == 3 and emulator.process.pid in running, f"not a wrapper, its shell and mGBA: {running}"
            emulator.command("ping")
            emulator.close()
        finally:
            gba.MGBA = real
            kill_emulators("check-c")
    print("a start through a wrapper that does not exec comes up: ok")


async def proc_cannot_tell() -> None:
    """/proc only ever adds safety: where it cannot say who listens, a start connects all the same."""
    net_tcp, readlink = gba.NET_TCP, os.readlink

    def denied(path: str) -> str:
        raise PermissionError(path)

    with socket.create_server(("127.0.0.1", 0)) as mine, tempfile.TemporaryDirectory() as folder:
        port = mine.getsockname()[1]
        assert gba.listens(os.getpid(), port) is True
        assert gba.listens(os.getppid(), port) is True, "a listener below the process did not count"
        other = subprocess.Popen(["sleep", "60"])
        try:
            assert gba.listens(other.pid, port) is False, "another's listener was not told apart"
        finally:
            other.kill()
            other.wait()
        os.readlink = denied
        try:
            assert gba.listens(os.getpid(), port) is None, "open files that may not be read"
        finally:
            os.readlink = readlink
        empty = Path(folder) / "tcp"
        empty.write_text("  sl  local_address rem_address   st\n")
        gba.NET_TCP = Path(folder) / "none"
        assert gba.listens(os.getpid(), port) is None, "no table"
        gba.NET_TCP = empty
        assert gba.listens(os.getpid(), port) is None, "a table that lists nothing"
        emulator = await asyncio.to_thread(gba.launch, "check-c", None)  # with that empty table
        gba.NET_TCP = net_tcp
        emulator.command("ping")
        emulator.close()
    print("where /proc cannot tell who listens, a start connects as before: ok")


async def main() -> None:
    # A player's client waits for a long call: moved to the background at 120 s, the next calls hang behind it (TLS-038).
    assert playthrough.CLIENT_ENV["CLAUDE_CODE_MCP_AUTO_BACKGROUND_MS"] == "0", playthrough.CLIENT_ENV
    # The same command and env as .mcp.json. stdio_client starts it and connects to its
    # stdin/stdout. It passes on only a few safe variables plus `env`, and mGBA needs
    # DISPLAY to open its window.
    server = StdioServerParameters(command="uv", args=["run", "--quiet", "agents/mcp/mcp_server.py"],
                                   cwd=REPO, env={"DISPLAY": os.environ.get("DISPLAY", ":0")})
    async with stdio_client(server) as (read, write), ClientSession(read, write) as session:
        await session.initialize()  # the MCP handshake: versions and capabilities

        tools = {tool.name for tool in (await session.list_tools()).tools}
        assert tools == EXPECTED_TOOLS, f"tools differ: {tools ^ EXPECTED_TOOLS}"
        print("tools:", ", ".join(sorted(tools)))

        # Two emulators, driven at the same time, like two agents would.
        await asyncio.gather(call(session, "start", name="check-a"), call(session, "start", name="check-b"))
        a, b = await asyncio.gather(
            call(session, "press", name="check-a", buttons="A", times=3),
            call(session, "wait", name="check-b", frames=300))
        print("check-a after 3 presses:", text(a), "| check-b after waiting:", text(b))

        print("status:", text(await call(session, "status", name="check-a")))
        print("party:", text(await call(session, "party", name="check-a")))
        print("read gMain:", text(await call(session, "read_memory", name="check-a", where="gMain", length=8)))

        shot = (await call(session, "screenshot", name="check-a"))[0]
        assert shot.type == "image" and shot.mime_type == "image/png", shot.type
        print(f"screenshot: {len(shot.data)} base64 characters of PNG")

        # A mistake should come back as a message Claude can read and fix (a ToolError).
        bad = await session.call_tool("press", {"name": "check-a", "buttons": "Z"})
        assert bad.is_error and "unknown button Z" in bad.content[0].text, bad.content[0].text
        print("bad button:", bad.content[0].text)

        await call(session, "save_state", name="check-a", label="intro")
        await call(session, "wait", name="check-a", frames=120)
        await call(session, "load_state", name="check-a", label="intro")
        print("save and load state: ok")

        # Another job with the same run name, in its own server process, must not empty the folder of a game that is
        # still being played (TLS-090). With resume it must not start a second game in it either.
        folder = REPO / "agents" / "runs" / "check-a"
        (folder / "marker").write_text("the first game's")
        first_files = [folder / "marker", folder / "game.gba", folder / "game.map", folder / "states" / "intro.ss"]
        stamps = lambda: [(p.stat().st_ino, p.stat().st_mtime_ns) for p in first_files]
        before = stamps()
        began = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
        async with stdio_client(server) as (read_b, write_b), ClientSession(read_b, write_b) as second:
            await second.initialize()
            for resume in (False, True):
                refused = await second.call_tool("start", {"name": "check-a", "resume": resume})
                said = refused.content[0].text
                assert refused.is_error and "'check-a' is in use: process " in said, said
                assert all(p.exists() for p in first_files) and stamps() == before, "the first game's files changed"
            print("a second start of a run in use:", said)
            # The third refusal in a row is the limit (TLS-098): the name is given up, a player gets an answer it can
            # read, and its server goes on. Asked once more, it is refused at once.
            given_up = await second.call_tool("start", {"name": "check-a", "resume": True})
            said = given_up.content[0].text
            assert given_up.is_error and "Given up after 3 refused starts" in said and "do not ask for it again" in said, said
            asked = time.monotonic()
            again = await second.call_tool("start", {"name": "check-a", "resume": True})
            assert again.is_error and "Given up after 4 refused starts" in again.content[0].text, again.content[0].text
            assert time.monotonic() - asked < 5, "a name that is given up was waited for again"
            failures = [json.loads(line) for line in (folder.parent / "refused.jsonl").read_text().splitlines()]
            assert [f["run"] for f in failures if f["run"] == "check-a" and f["first_refused"] >= began] == ["check-a"], failures
            assert all(p.exists() for p in first_files) and stamps() == before, "the first game's files changed"
            print("the third refusal gives the name up, once, and the server goes on: ok")
            await call(session, "screenshot", name="check-a")  # the first game plays on
            await call(session, "stop", name="check-a")
            await call(second, "start", name="check-a")
            assert not (folder / "marker").exists(), "the folder of the closed game was not started fresh"
            await call(second, "stop", name="check-a")
            print("the same name starts once the first game is closed: ok")

            # While a job starts a run, there is a moment with the folder made and no emulator running yet. The folder
            # is already its own then (between a close and the next start it is nobody's). This process is that job,
            # and the second server asks for the name in the middle of the start: after the folder is made, before
            # mGBA runs.
            loop, free_port, asked = asyncio.get_running_loop(), gba.free_port, []

            def ask_during_the_start() -> int:
                asked.append(asyncio.run_coroutine_threadsafe(second.call_tool("start", {"name": "check-a"}), loop).result())
                return free_port()

            gba.free_port = ask_during_the_start
            restarted = await asyncio.to_thread(gba.launch, "check-a", None)
            gba.free_port = free_port
            said = asked[0].content[0].text
            assert asked[0].is_error and "'check-a' is in use: " in said, f"a start in the middle of a restart: {said}"
            assert len(gba.emulators_on(folder / "game.gba")) == 1, "not one emulator on the folder"
            restarted.close()
            await call(second, "start", name="check-a")  # close() gave the folder up
            await call(second, "stop", name="check-a")
            print("a run that is being restarted is refused too: ok")

        try:
            await two_starts_on_one_port()
            await a_start_through_a_wrapper()
            await proc_cannot_tell()
        finally:
            kill_emulators("check-c", "check-d")

        await call(session, "stop", name="check-b")
        print("all checks passed")


asyncio.run(main())
