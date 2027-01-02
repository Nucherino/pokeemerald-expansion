"""agents/orchestrator/worktrees.py on a made-up repository in a temporary folder. Every worktree that is removed here
is one the test made there; the script is always given that repository as its ROOT.

    python3 -m unittest discover -s agents/orchestrator/tests
"""
import contextlib
import io
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

HERE = Path(__file__).resolve().parent
SCRIPT = HERE.parent / "worktrees.py"
sys.path.insert(0, str(HERE.parent))
import worktrees  # noqa: E402

CLEAN = {name: value for name, value in os.environ.items()
         if not name.startswith("GIT_") and name != worktrees.LIMIT_VARIABLE}
ENV = {**CLEAN, "GIT_CONFIG_GLOBAL": os.devnull, "GIT_CONFIG_NOSYSTEM": "1",
       **{f"GIT_{role}_{what}": "made-up" for role in ("AUTHOR", "COMMITTER") for what in ("NAME", "EMAIL")}}


class Repository(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.scratch = Path(folder.name).resolve()
        self.main = self.scratch / "main"
        self.main.mkdir()
        self.git(self.main, "init", "--quiet", "--initial-branch=work")
        (self.main / ".gitignore").write_text("build/\nruns/\n")
        (self.main / "file.txt").write_text("one\n")
        self.commit(self.main, "one")
        self.git(self.main, "update-ref", "refs/remotes/origin/dev", "HEAD")

    def git(self, folder, *words):
        subprocess.run(["git", "-C", str(folder), *words], check=True, capture_output=True, env=ENV)

    def commit(self, folder, message):
        self.git(folder, "add", "-A")
        self.git(folder, "commit", "--quiet", "--allow-empty", "-m", message)

    def worktree(self, name, *words, at=None):
        path = (at or self.scratch) / name
        self.git(self.main, "worktree", "add", "--quiet", *(words or ("-b", name)), str(path))
        return path

    def process_in(self, folder):
        process = subprocess.Popen([sys.executable, "-c", "import sys; sys.stdin.read()"], cwd=folder, stdin=subprocess.PIPE)
        self.addCleanup(process.communicate)  # closes its input, so it ends
        return process

    def run_script(self, *words, root=None, env=ENV):
        done = subprocess.run([sys.executable, str(SCRIPT), str(root or self.main), *words],
                              capture_output=True, text=True, env=env, cwd=self.scratch)
        return done.returncode, done.stdout.splitlines(), done.stderr

    def line(self, lines, path):
        """The one line about this worktree."""
        found = [line for line in lines if f"{path}:" in line or line.split(" (")[0].endswith(f" {path}")]
        self.assertEqual(len(found), 1, f"{path} in {lines}")
        return found[0]


def needs_processes(test):
    """On a machine where the script cannot read the processes it keeps every worktree (one test of its own says so)."""
    why = worktrees.processes_inside(str(test.scratch))[1]
    if why:
        test.skipTest(why)


class TheFour(Repository):
    """The ticket's four: landed and clean, landed with a change, not landed, landed with a process inside."""

    def setUp(self):
        super().setUp()
        needs_processes(self)
        self.clean = self.worktree("clean")
        self.changed = self.worktree("changed")
        (self.changed / "file.txt").write_text("two\n")
        self.ahead = self.worktree("ahead")
        self.commit(self.ahead, "not landed")
        self.busy = self.worktree("busy")
        (self.busy / "build").mkdir()
        self.process = self.process_in(self.busy / "build")  # below the folder counts
        self.all = [self.main, self.clean, self.changed, self.ahead, self.busy]

    def kept_for_their_reasons(self, lines):
        self.assertTrue(self.line(lines, self.main).startswith("kept: "))
        self.assertIn("the main checkout", self.line(lines, self.main))
        for path, reason in [(self.changed, "uncommitted or untracked files"), (self.ahead, "head not in origin/dev or work"),
                             (self.busy, f"a process inside (pid {self.process.pid})")]:
            self.assertEqual(self.line(lines, path), f"kept: {path}: {reason}")

    def test_dry_run_names_them_and_removes_nothing(self):
        for words in (["--dry-run"], ["--remove-landed", "--dry-run"]):
            code, lines, errors = self.run_script(*words, "--limit-gb", "0")
            self.assertEqual((code, errors), (0, ""))
            self.assertTrue(self.line(lines, self.clean).startswith(f"would remove: {self.clean} ("))
            self.kept_for_their_reasons(lines)
            self.assertIn("would remove 1 of 5 worktrees (0.0 GB)", lines)
            self.assertTrue(all(path.is_dir() for path in self.all))

    def test_remove_landed_removes_the_first_alone(self):
        code, lines, errors = self.run_script("--remove-landed", "--limit-gb", "0")
        self.assertEqual((code, errors), (0, ""))
        self.assertTrue(self.line(lines, self.clean).startswith(f"removed: {self.clean} ("))
        self.kept_for_their_reasons(lines)
        self.assertEqual([path.is_dir() for path in self.all], [True, False, True, True, True])
        self.assertEqual((self.changed / "file.txt").read_text(), "two\n")
        self.git(self.main, "rev-parse", "--verify", "clean")  # its branch stays

    def test_the_list_has_sizes_and_the_free_room_and_changes_nothing(self):
        code, lines, _ = self.run_script("--limit-gb", "0")
        self.assertEqual(code, 0)
        for path in self.all:
            self.assertRegex(self.line(lines, path), r": \d+\.\d GB; branch ")
        self.assertTrue(self.line(lines, self.clean).endswith("; head in origin/dev or work; no uncommitted work; "
                                                             "no process inside; can go"))
        self.assertIn("can go: 1 of 5 worktrees (0.0 GB)", lines)
        self.assertRegex(lines[-1], r"^free room: \d+\.\d GB \(limit 0 GB\)$")
        self.assertTrue(all(path.is_dir() for path in self.all))
        _, lines, _ = self.run_script("--no-size", "--limit-gb", "0")
        self.assertIn(f"{self.clean}: branch clean;", self.line(lines, self.clean))


class TheRoom(Repository):
    def test_the_warning_and_the_exit_code_under_the_limit(self):
        for words, env in [(["--limit-gb", "1000000000"], ENV), ([], {**ENV, worktrees.LIMIT_VARIABLE: "1000000000"}),
                           (["--remove-landed", "--limit-gb", "1000000000"], ENV)]:
            code, lines, _ = self.run_script(*words, env=env)
            self.assertEqual(code, 1)
            self.assertTrue(lines[-1].startswith("WARNING: under 1e+09 GB free"), lines)
        code, lines, _ = self.run_script("--limit-gb", "0", env={**ENV, worktrees.LIMIT_VARIABLE: "1000000000"})
        self.assertEqual(code, 0)  # the option is the stronger
        self.assertFalse([line for line in lines if "WARNING" in line])

    def test_the_limit_of_its_own_is_15(self):
        self.assertEqual(worktrees.LIMIT_GB, 15)
        _, lines, _ = self.run_script()
        self.assertIn("(limit 15 GB)", "\n".join(lines))

    def test_what_is_refused(self):
        for words in (["--limit-gb", "much"], ["--limit-gb", "-1"], ["--remove"], ["--force"]):
            code, _, errors = self.run_script(*words)
            self.assertEqual(code, 2, words)
            self.assertTrue(errors)
        code, _, errors = self.run_script(root=self.scratch)
        self.assertEqual(code, 2)
        self.assertIn("not in a checkout", errors)


class WhatElseStays(Repository):
    def setUp(self):
        super().setUp()
        needs_processes(self)

    def remove(self, *words, **how):
        code, lines, errors = self.run_script("--remove-landed", "--no-size", "--limit-gb", "0", *words, **how)
        self.assertEqual((code, errors), (0, ""))
        return lines

    def test_a_locked_one(self):
        path = self.worktree("held")
        self.git(self.main, "worktree", "lock", "--reason", "an agent works here", str(path))
        self.assertEqual(self.line(self.remove(), path), f"kept: {path}: locked (an agent works here)")
        self.assertTrue(path.is_dir())

    def test_an_untracked_file_is_work_and_an_ignored_one_is_not(self):
        new, built = self.worktree("new"), self.worktree("built")
        (new / "notes.md").write_text("only here\n")
        (built / "build").mkdir()
        (built / "build" / "rom").write_text("x")
        self.git(self.main, "config", "status.showUntrackedFiles", "no")  # git's own look before a removal would miss it
        lines = self.remove()
        self.assertIn("uncommitted or untracked files", self.line(lines, new))
        self.assertTrue((new / "notes.md").is_file())
        self.assertFalse(built.exists())

    def kept(self, lines, path, reason):
        self.assertEqual(self.line(lines, path), f"kept: {path}: {reason}")
        self.assertTrue(path.is_dir(), path)

    def in_process(self, *words):
        said = io.StringIO()
        with mock.patch.dict(os.environ, ENV, clear=True), contextlib.redirect_stdout(said):
            worktrees.main([str(self.main), "--limit-gb", "0", *words])
        return said.getvalue().splitlines()

    def test_a_folder_that_is_a_link_is_left_alone_and_git_is_not_asked_there(self):
        path = self.worktree("linked")
        (path / "build").mkdir()
        (path / "build" / "rom").write_text("x")
        target = self.scratch / "moved"
        path.rename(target)
        path.symlink_to(target, target_is_directory=True)
        real, calls = worktrees.git, []

        def watched(folder, *words):
            calls.append((os.path.realpath(folder), words))
            return real(folder, *words)

        with mock.patch.object(worktrees, "git", watched):
            lines = self.in_process("--remove-landed")
        self.kept(lines, path, "its folder is a link, or lies behind one")
        self.assertTrue((target / "file.txt").is_file() and (target / "build" / "rom").is_file())
        self.assertFalse([call for call in calls if call[0] == str(target) or call[1][:2] == ("worktree", "remove")])
        self.assertIn(str(path), "\n".join(worktrees.text(real(str(self.main), "worktree", "list").stdout).split()))

    def test_a_lasting_branchs_checkout_stays(self):
        dev, master = self.worktree("dev"), self.worktree("master")
        lines = self.remove()
        for path in (dev, master):
            self.kept(lines, path, "a lasting branch's checkout")

    def test_ignored_runs_keep_it_unless_with_runs_is_given(self):
        players, saved = self.worktree("players"), self.worktree("saved")
        for path, folder in [(players, "agents/runs/gate-parts"), (saved, "agents/saved_runs/runs")]:
            (path / folder).mkdir(parents=True)
            (path / folder / "plan.json").write_text("1234567")
        for words in ((), ("--dry-run",)):
            _, lines, _ = self.run_script("--limit-gb", "0", *words)
            self.assertIn("ignored files that may be the only copy (agents/runs 7 bytes; --with-runs deletes them)",
                          self.line(lines, players))
            self.assertIn("(agents/saved_runs 7 bytes; ", self.line(lines, saved))
        lines = self.remove()
        self.assertTrue(players.is_dir() and saved.is_dir(), lines)
        lines = self.remove("--with-runs")
        self.assertEqual(self.line(lines, players), f"removed: {players} (with its ignored agents/runs 7 bytes)")
        self.assertFalse(players.exists() or saved.exists())

    def test_a_file_marked_unchanged_keeps_it(self):
        assumed, skipped = self.worktree("assumed"), self.worktree("skipped")
        self.git(assumed, "update-index", "--assume-unchanged", "file.txt")
        self.git(skipped, "update-index", "--skip-worktree", "file.txt")
        for path in (assumed, skipped):
            (path / "file.txt").write_text("git status does not see this\n")
        lines = self.remove()
        for path in (assumed, skipped):
            self.kept(lines, path, "files marked assume-unchanged or skip-worktree")
            self.assertEqual((path / "file.txt").read_text(), "git status does not see this\n")

    def test_an_operation_in_progress_keeps_it(self):
        path = self.worktree("half")
        own = self.main / ".git" / "worktrees" / "half"
        for name in ("MERGE_HEAD", "rebase-merge", "rebase-apply", "CHERRY_PICK_HEAD", "REVERT_HEAD", "sequencer",
                     "BISECT_LOG"):
            (own / name).write_text((self.main / ".git" / "refs" / "heads" / "work").read_text())
            self.kept(self.remove("--dry-run"), path, f"an operation is in progress ({name})")
            (own / name).unlink()
        self.assertIn(f"would remove: {path}", self.remove("--dry-run"))

    def test_a_detached_one_whose_reflog_alone_holds_a_commit(self):
        path = self.worktree("tried", "--detach")
        self.commit(path, "made here, then left")
        self.git(path, "checkout", "--quiet", "--detach", "work")
        self.kept(self.remove(), path, "its reflog holds a commit that is not in origin/dev or work")

    def test_a_detached_one_whose_reflog_cannot_be_read(self):
        path = self.worktree("blind", "--detach")
        log = self.main / ".git" / "worktrees" / "blind" / "logs" / "HEAD"
        log.write_text("torn\n")
        self.kept(self.remove(), path, "cannot tell what its reflog holds")
        log.unlink()
        self.kept(self.remove(), path, "cannot tell what its reflog holds")

    def test_an_open_file_keeps_it(self):
        path = self.worktree("read")
        with open(path / "file.txt") as handle:  # another process holds it; its folder and command line are elsewhere
            process = subprocess.Popen([sys.executable, "-c", "import sys; sys.stdin.read()"], cwd=self.scratch,
                                       stdin=subprocess.PIPE, stderr=handle)
        self.addCleanup(process.communicate)
        self.kept(self.remove(), path, f"a process inside (pid {process.pid})")

    def test_a_command_line_that_names_it_keeps_it(self):
        named, other = self.worktree("named"), self.worktree("name")
        process = subprocess.Popen([sys.executable, "-c", "import sys; sys.stdin.read()", f"--rom={named}/file.txt"],
                                   cwd=self.scratch, stdin=subprocess.PIPE)
        self.addCleanup(process.communicate)
        lines = self.remove()
        self.kept(lines, named, f"a process inside (pid {process.pid})")
        self.assertFalse(other.exists())  # a name that only begins the same is another folder

    def test_detached_counts_by_its_head(self):
        old = self.worktree("old", "--detach")
        ahead = self.worktree("ahead", "--detach")
        self.commit(ahead, "not landed")
        self.remove()
        self.assertEqual((old.exists(), ahead.exists()), (False, True))

    def test_landed_in_the_current_branch_or_in_origin_dev_is_enough(self):
        merged = self.worktree("merged")
        self.commit(merged, "merged here, not yet on dev")
        self.git(self.main, "merge", "--quiet", "--ff-only", "merged")
        dev = self.worktree("dev-side")
        self.commit(dev, "on dev, not in this branch")
        self.git(self.main, "update-ref", "refs/remotes/origin/dev", "refs/heads/dev-side")
        self.remove()
        self.assertEqual((merged.exists(), dev.exists()), (False, False))

    def test_the_checkout_it_runs_in(self):
        here = self.worktree("here")
        lines = self.remove(root=here)
        self.assertIn("the checkout this script runs in", self.line(lines, here))
        self.assertIn("the main checkout", self.line(lines, self.main))
        self.assertTrue(here.is_dir() and self.main.is_dir())

    def test_one_with_a_worktree_inside_it(self):
        outer = self.worktree("outer")
        inner = self.worktree("inner", at=outer / "build")  # ignored there: git would take it along
        (inner / "notes.md").write_text("only here\n")
        lines = self.remove()
        self.assertIn(f"another worktree lies inside it ({inner})", self.line(lines, outer))
        self.assertTrue((inner / "notes.md").is_file())

    def test_a_missing_folder_and_a_folder_that_is_no_worktree(self):
        gone = self.worktree("gone")
        gone.rename(self.scratch / "moved-by-hand")
        lines = self.remove()
        self.assertIn("its folder is not there", self.line(lines, gone))
        self.assertTrue((self.scratch / "moved-by-hand" / "file.txt").is_file())

    def test_one_that_lost_its_git_file(self):
        torn = self.worktree("torn", at=self.main / "build")
        (torn / ".git").unlink()
        lines = self.remove()
        self.assertIn("cannot tell whether it holds work", self.line(lines, torn))
        self.assertTrue((torn / "file.txt").is_file())

    def test_no_proc_keeps_all_of_them(self):
        path = self.worktree("clean")
        said = io.StringIO()
        with mock.patch.object(worktrees, "PROC", self.scratch / "no-proc"), mock.patch.dict(os.environ, ENV, clear=True), \
                contextlib.redirect_stdout(said):
            worktrees.main([str(self.main), "--remove-landed", "--limit-gb", "0"])
        self.assertIn("cannot tell whether a process is inside", self.line(said.getvalue().splitlines(), path))
        self.assertTrue(path.is_dir())

    def test_a_process_whose_folder_may_not_be_read(self):
        path = self.worktree("clean")
        real = os.readlink
        for number, reasons in [(str(os.getpid()), f"process {os.getpid()} cannot be read"), ("1", None)]:
            def readlink(link, *words, **more):
                if str(link) == f"/proc/{number}/cwd":
                    raise PermissionError(13, "made up")
                return real(link, *words, **more)

            with mock.patch.object(worktrees.os, "readlink", readlink):
                _, why = worktrees.processes_inside(str(path))
            self.assertEqual(why, reasons)

    def test_what_git_refuses_stays_with_its_reason(self):
        path = self.worktree("clean")
        real = worktrees.git

        def refusing(folder, *words):
            if words[:2] == ("worktree", "remove"):
                self.assertNotIn("--force", words)
                return subprocess.CompletedProcess(words, 128, b"", b"fatal: made-up refusal\n")
            return real(folder, *words)

        said = io.StringIO()
        with mock.patch.object(worktrees, "git", refusing), mock.patch.dict(os.environ, ENV, clear=True), \
                contextlib.redirect_stdout(said):
            worktrees.main([str(self.main), "--remove-landed", "--limit-gb", "0"])
        lines = said.getvalue().splitlines()
        self.assertEqual(self.line(lines, path), f"kept: {path}: git refused: fatal: made-up refusal")
        self.assertIn("removed 0 of 2 worktrees", "\n".join(lines))
        self.assertTrue(path.is_dir())

    def test_a_hooks_variables_do_not_point_it_elsewhere(self):
        changed = self.worktree("changed")
        (changed / "file.txt").write_text("two\n")
        lines = self.remove(env={**ENV, "GIT_DIR": str(self.main / ".git"), "GIT_WORK_TREE": str(self.main)})
        self.assertIn("uncommitted or untracked files", self.line(lines, changed))


if __name__ == "__main__":
    unittest.main()
