"""agents/orchestrator/workflows/: after_accept.py, merge_ticket.py, diff_check.py and sets_check.py, in made-up
repositories with a copy of the real ticket tool. Nothing of this repository is written.

    python3 -m unittest agents/orchestrator/tests/test_workflows.py
"""
import os
import shlex
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[2]
WORKFLOWS = HERE.parent / "workflows"
CLEAN = {name: value for name, value in os.environ.items() if not name.startswith("GIT_")}
TEN = "".join(f"line {n}\n" for n in range(10))
MESSAGE = "TLS-001: the made-up change\n\nMade-Up-Trailer: kept\n"


def run(*words, cwd, ok=True) -> subprocess.CompletedProcess:
    done = subprocess.run([str(w) for w in words], cwd=cwd, capture_output=True, text=True, env=CLEAN)
    if ok and done.returncode:
        raise AssertionError(f"{words}: {done.stdout}{done.stderr}")
    return done


def git(folder: Path, *words) -> str:
    return run("git", *words, cwd=folder).stdout.strip()


def ticket(repo: Path, *words) -> str:
    return run(sys.executable, "-B", repo / "agents/tickets/ticket.py", *words, cwd=repo).stdout


def commit(folder: Path, files: dict, message: str = "made up") -> str:
    for name, text in files.items():
        (folder / name).parent.mkdir(parents=True, exist_ok=True)
        (folder / name).write_text(text)
    git(folder, "add", "-A")
    git(folder, "commit", "-qm", message)
    return git(folder, "rev-parse", "HEAD")


def make_template(repo: Path) -> None:
    """A repository on `dev` with one ticket, TLS-001, whose paths are src/ and which is being built."""
    repo.mkdir()
    git(repo, "init", "-q", "-b", "dev")
    for name, value in (("user.name", "made up"), ("user.email", "made@up.invalid"), ("commit.gpgsign", "false")):
        git(repo, "config", name, value)
    (repo / "agents/tickets").mkdir(parents=True)
    shutil.copy(REPO / "agents/tickets/ticket.py", repo / "agents/tickets/ticket.py")
    ticket(repo, "new", "tools", "A made-up change")
    for name, text in (("What", "A change."), ("Accepted when", "It is there.")):
        ticket(repo, "section", "TLS-001", name, text)
    for name, value in (("paths", "src/"), ("assignee", "coder"), ("tests", "none")):
        ticket(repo, "set", "TLS-001", name, value)
    for state in ("analyzed", "proposed", "approved", "implementing"):
        ticket(repo, "move", "TLS-001", state)
    commit(repo, {"src/a.txt": TEN, "src/gone.txt": "to be removed\n", "other.txt": "beside\n",
                  "tests/docs_check.py": "print('made-up documents: 0 faults')\n", ".gitignore": "__pycache__\n*.local\n"})


class Made(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.template = tempfile.TemporaryDirectory()
        cls.addClassCleanup(cls.template.cleanup)
        make_template(Path(cls.template.name) / "repo")

    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.tmp = Path(folder.name).resolve()
        self.repo, self.worktree = self.tmp / "repo", self.tmp / "builder"
        shutil.copytree(Path(self.template.name) / "repo", self.repo)
        git(self.repo, "worktree", "add", "-q", "-b", "t/made-up", self.worktree)
        for name, text in (("message", MESSAGE), ("accept", "--verdict=fix was my first thought; it holds."), ("ready", "- ready")):
            (self.tmp / name).write_text(text + "\n")

    def build(self):
        """The builder's change: a commit of its own, then what it left uncommitted: a new file and a removed one."""
        self.own = commit(self.worktree, {"src/a.txt": TEN.replace("line 1\n", "built\n")}, "the agent's own words")
        (self.worktree / "src/new.txt").write_text("new\n")
        (self.worktree / "src/gone.txt").unlink()

    def script(self, name, *words):
        return run(sys.executable, "-B", WORKFLOWS / name, *words, cwd=self.tmp, ok=False)

    def merge(self, *more):
        return self.script("after_accept.py", "merge", "TLS-001", "--worktree", self.worktree, "--message",
                           self.tmp / "message", "--accept", self.tmp / "accept", "--repo", self.repo, *more)

    def close(self, sha, *more):
        return self.script("after_accept.py", "close", "TLS-001", "--commit", sha, "--ready", self.tmp / "ready",
                           "--repo", self.repo, *more)

    def state(self):
        """All that a refusal must leave: HEAD, what git says about the checkout, and every file byte for byte."""
        files = {str(p.relative_to(self.repo)): p.read_bytes() for p in sorted(self.repo.rglob("*"))
                 if p.is_file() and ".git" not in p.parts}
        return git(self.repo, "rev-parse", "HEAD"), git(self.repo, "status", "--porcelain"), files

    def refused(self, done, *said):
        self.assertEqual(done.returncode, 1, done.stdout + done.stderr)
        for words in said:
            self.assertIn(words, done.stderr)

    def on_both(self, files: dict):
        """A commit of the branch that the worktree was made from."""
        commit(self.repo, files)
        git(self.worktree, "merge", "-q", "--ff-only", "dev")

    def tool_that(self, when: str, then: str):
        """The made-up repository's ticket tool, which does `then` where `when` holds; the trial on a copy is the call
        with GIT_DIR set."""
        path = self.repo / "agents/tickets/ticket.py"
        mark = 'if __name__ == "__main__":'
        trap = f"import os, subprocess\nif __name__ == '__main__' and ({when}):\n    {then}\n\n\n"
        commit(self.repo, {"agents/tickets/ticket.py": path.read_text().replace(mark, trap + mark)})

    def the_ticket(self, folder="open"):
        return next((self.repo / "agents/tickets" / folder).glob("TLS-001-*.md")).read_text()


class Merge(Made):
    def test_one_commit_equal_to_the_worktree_and_the_ticket_in_review(self):
        self.build()
        before = git(self.repo, "rev-parse", "HEAD")
        done = self.merge()
        self.assertEqual(done.returncode, 0, done.stdout + done.stderr)
        sha = git(self.repo, "rev-parse", "HEAD")
        self.assertEqual(git(self.repo, "rev-parse", "HEAD^@"), before)  # one commit, one parent: not the agent's
        self.assertEqual(git(self.repo, "log", "-1", "--format=%B"), MESSAGE.strip())
        self.assertEqual(git(self.repo, "show", "--name-status", "--no-renames", "--format=", "HEAD"),
                         "M\tsrc/a.txt\nD\tsrc/gone.txt\nA\tsrc/new.txt")
        for name in ("src/a.txt", "src/new.txt"):
            self.assertEqual((self.repo / name).read_bytes(), (self.worktree / name).read_bytes())
        self.assertFalse((self.repo / "src/gone.txt").exists())
        self.assertEqual(git(self.worktree, "rev-parse", "HEAD"), self.own)  # the worktree is as the builder left it
        self.assertIn("?? src/new.txt", git(self.worktree, "status", "--porcelain"))
        text = self.the_ticket()
        self.assertIn("status: review\n", text)
        self.assertIn("reviewer: code-reviewer\n", text)
        self.assertIn(f"code-reviewer: verdict accept for commit {sha}: --verdict=fix was my first thought; it holds.", text)
        self.assertIn(f"orchestrator: merged as one commit, {sha[:10]}", text)
        self.assertIn(f"worktree remove --force {self.worktree}", done.stdout)
        self.assertTrue(self.worktree.is_dir())

    def test_a_message_without_the_tickets_id_is_refused(self):
        self.build()
        (self.tmp / "message").write_text("TLS-0011: another one\n\nTLS-001 only here\n")
        before = self.state()
        self.refused(self.merge(), "does not hold TLS-001")
        self.assertEqual(self.state(), before)

    def test_merge_ticket_alone_refuses_a_changed_checkout_and_else_makes_the_one_commit(self):
        def alone():
            return self.script("merge_ticket.py", self.worktree, "--message", self.tmp / "message", "--repo", self.repo)
        self.build()
        (self.repo / "other.txt").write_text("not committed\n")
        before = self.state()
        self.refused(alone(), "has changes")
        self.assertEqual(self.state(), before)
        git(self.repo, "checkout", "-q", "other.txt")
        done = alone()
        self.assertEqual(done.returncode, 0, done.stdout + done.stderr)
        self.assertEqual(git(self.repo, "rev-parse", "HEAD^@"), before[0])
        git(self.worktree, "add", "-A")
        self.assertEqual(git(self.repo, "rev-parse", "HEAD^{tree}"), git(self.worktree, "write-tree"))
        self.assertIn("status: implementing\n", self.the_ticket())

    def test_a_conflict_leaves_the_checkout_unchanged(self):
        self.build()
        commit(self.repo, {"src/a.txt": TEN.replace("line 1\n", "somebody else\n")})
        before = self.state()
        self.refused(self.merge("--looked-at", "read"), "conflict", "src/a.txt")
        self.assertEqual(self.state(), before)

    def test_a_file_changed_by_somebody_else_is_named_and_needs_looked_at(self):
        self.build()
        commit(self.repo, {"src/a.txt": TEN.replace("line 8\n", "somebody else\n")})
        before = self.state()
        self.refused(self.merge(), "does not cover: src/a.txt")
        self.assertEqual(self.state(), before)
        done = self.merge("--looked-at", "--yes")
        self.assertEqual(done.returncode, 0, done.stdout + done.stderr)
        self.assertEqual((self.repo / "src/a.txt").read_text(), TEN.replace("line 1\n", "built\n").replace("line 8\n", "somebody else\n"))
        self.assertIn("since the worktree was made: src/a.txt. Looked at: --yes", self.the_ticket())

    def test_a_failing_check_leaves_everything_unchanged(self):
        self.build()
        before = self.state()
        # the first command fails and the second would pass: the check has still failed
        done = self.merge("--check", "test -f src/new.txt", "--check", "echo the last words; false; true")
        self.refused(done, "the check failed", "the last words")
        self.assertEqual(self.state(), before)

    def test_the_documents_check_runs_without_being_asked_for(self):
        self.build()
        commit(self.repo, {"tests/docs_check.py": "raise SystemExit('a made-up fault')\n"})
        before = self.state()
        self.refused(self.merge(), "tests/docs_check.py", "a made-up fault")
        self.assertEqual(self.state(), before)

    def test_a_file_git_does_not_track_is_not_written_over(self):
        self.build()
        for name in ("src/kept.local", "src/place.local/inner"):
            (self.worktree / name).parent.mkdir(exist_ok=True)
            (self.worktree / name).write_text("the builder's\n")
            git(self.worktree, "add", "-f", name)
        (self.repo / "src/kept.local").write_text("ignored, and mine\n")
        (self.repo / "src/place.local").write_text("a file where a folder would be\n")
        before = self.state()
        self.refused(self.merge("--check", "false"), "does not track", "src/kept.local", "src/place.local")
        self.assertEqual(self.state(), before)

    def test_a_file_the_branch_moved_is_not_written_in_its_new_place(self):
        self.build()
        git(self.repo, "mv", "src/a.txt", "moved.txt")
        git(self.repo, "commit", "-qm", "moved")
        before = self.state()
        self.refused(self.merge("--looked-at", "read", "--check", "false"), "does not hold", "moved.txt")
        self.assertEqual(self.state(), before)

    def test_a_failed_check_takes_out_a_file_both_sides_removed(self):
        self.build()
        (self.repo / "src/gone.txt").unlink()
        commit(self.repo, {})
        before = self.state()
        self.refused(self.merge("--check", "false"), "the check failed")
        self.assertEqual(self.state(), before)

    def test_a_failed_check_takes_out_files_turned_into_folders_and_back(self):
        self.on_both({"src/f/inner": "in a folder\n"})
        shutil.rmtree(self.worktree / "src/f")
        (self.worktree / "src/f").write_text("now a file\n")
        (self.worktree / "src/a.txt").unlink()
        (self.worktree / "src/a.txt").mkdir()
        (self.worktree / "src/a.txt/inner").write_text("now a folder\n")
        before = self.state()
        self.refused(self.merge("--check", "false"), "the check failed")
        self.assertEqual(self.state(), before)

    def test_a_change_that_cannot_be_taken_out_still_names_the_check(self):
        self.build()
        done = self.merge("--check", "touch .git/index.lock; echo the last words; false")
        self.refused(done, "the check failed", "the last words", "STILL STAGED", "index.lock")

    def test_a_check_that_rewrites_a_tracked_file_ends_the_run(self):
        self.build()
        before = self.state()
        self.refused(self.merge("--check", "echo more >> src/a.txt"), "rewritten while the checks ran", "src/a.txt")
        self.assertEqual(self.state(), before)

    def test_a_detached_head_is_refused(self):
        self.build()
        git(self.repo, "checkout", "-q", "--detach")
        before = self.state()
        self.refused(self.merge(), "detached")
        self.assertEqual(self.state(), before)

    def test_a_report_with_another_verdict_is_not_recorded(self):
        self.build()
        (self.tmp / "accept").write_text('{"verdict": "fix", "log_line": "not yet"}\n')
        before = self.state()
        self.refused(self.merge(), "gives the verdict 'fix'")
        self.assertEqual(self.state(), before)

    def test_the_accept_is_recorded_under_the_tickets_own_reviewer(self):
        self.build()
        ticket(self.repo, "set", "TLS-001", "reviewer", "doc-reviewer")
        commit(self.repo, {})
        done = self.merge()
        self.assertEqual(done.returncode, 0, done.stdout + done.stderr)
        self.assertIn(" on dev.", done.stdout)
        text = self.the_ticket()
        self.assertIn("reviewer: doc-reviewer\n", text)
        self.assertIn("doc-reviewer: verdict accept for commit", text)
        self.assertNotIn("code-reviewer", text)

    def test_a_commit_made_since_is_not_dropped(self):
        self.build()
        self.tool_that("'review' in sys.argv", "subprocess.run(['git', '-C', os.environ['GIT_WORK_TREE'], 'commit', "
                       "'-q', '--allow-empty', '-m', 'somebody else']); sys.exit('made-up refusal')")
        self.refused(self.merge(), "made-up refusal", "is NOT taken back")
        self.assertEqual(git(self.repo, "log", "-1", "--format=%s"), "somebody else")
        self.assertEqual(git(self.repo, "log", "-1", "--format=%s", "HEAD~1"), MESSAGE.split("\n")[0])

    def test_a_refusal_at_the_first_real_call_takes_the_commit_back(self):
        self.build()
        self.tool_that("'testing' in sys.argv and 'GIT_DIR' not in os.environ", "sys.exit('made-up refusal')")
        before = self.state()
        done = self.merge()
        self.refused(done, "made-up refusal", "is taken back")
        self.assertNotIn("HALF DONE", done.stderr)
        self.assertEqual(self.state(), before)

    def test_a_first_call_that_wrote_and_then_failed_is_half_done(self):
        self.build()
        self.tool_that("'testing' in sys.argv and 'GIT_DIR' not in os.environ",
                       "sys.exit('not finished: made up is written')")
        before = git(self.repo, "rev-parse", "HEAD")
        self.refused(self.merge(), "HALF DONE", "1 of 5 are in the real folder")
        self.assertEqual(git(self.repo, "rev-parse", "HEAD~1"), before)  # the commit stays

    def test_a_refusal_at_a_later_real_call_says_what_is_left_to_type(self):
        self.build()
        trip = self.tmp / "trip"  # while it is there, the real folder refuses the move to review
        self.tool_that(f"'review' in sys.argv and 'GIT_DIR' not in os.environ and os.path.exists({str(trip)!r})",
                       "sys.exit('made-up refusal')")
        trip.write_text("")
        done = self.merge()
        sha = git(self.repo, "rev-parse", "HEAD")
        self.refused(done, "made-up refusal", f"HALF DONE for commit {sha}", "4 of 5 are in the real folder")
        self.assertIn("status: testing\n", self.the_ticket())
        trip.unlink()
        left = done.stderr.split("Left, to be typed in ")[1].split("\n")[1:]
        self.assertEqual(len([line for line in left if line.startswith("  python3 ")]), 1, done.stderr)
        run(sys.executable, *shlex.split(left[0])[1:], cwd=self.repo)
        self.assertIn("status: review\n", self.the_ticket())

    def test_a_file_outside_the_paths_is_refused_unless_named(self):
        self.build()
        (self.worktree / "other.txt").write_text("also changed\n")
        before = self.state()
        self.refused(self.merge(), "outside the paths", "other.txt")
        self.assertEqual(self.state(), before)
        done = self.merge("--also", "other.txt")
        self.assertEqual(done.returncode, 0, done.stdout + done.stderr)
        self.assertEqual((self.repo / "other.txt").read_text(), "also changed\n")

    def test_a_refusal_of_the_ticket_tool_leaves_no_half_done_move(self):
        self.build()
        # the Log says code-reviewer built it once: the tool takes the two lines and refuses the reviewer after them
        ticket(self.repo, "set", "TLS-001", "assignee", "code-reviewer")
        ticket(self.repo, "set", "TLS-001", "assignee", "coder")
        commit(self.repo, {})
        before = self.state()
        self.refused(self.merge(), "built TLS-001 at some time", "is taken back")
        self.assertEqual(self.state(), before)


class AfterTheMerge(Made):
    def setUp(self):
        super().setUp()
        self.build()
        done = self.merge()
        self.assertEqual(done.returncode, 0, done.stdout + done.stderr)
        self.sha = git(self.repo, "rev-parse", "HEAD")
        commit(self.repo, {}, "the ticket's lines")

    def test_close_records_qa_and_completes(self):
        done = self.close(self.sha[:12], "--line", "--done")
        self.assertEqual(done.returncode, 0, done.stdout + done.stderr)
        text = self.the_ticket("archive")
        self.assertIn("status: complete\n", text)
        self.assertIn(f"qa-release: verdict ready for commit {self.sha}: - ready", text)
        self.assertIn("orchestrator: --done", text)

    def test_close_takes_a_commits_id_and_no_name(self):
        git(self.repo, "branch", "cafe")
        before = self.state()
        for name in ("HEAD", "dev", "cafe"):
            self.refused(self.close(name), "is not the id of a commit")
        self.assertEqual(self.state(), before)

    def test_close_refuses_a_report_that_is_not_ready(self):
        (self.tmp / "ready").write_text('{"verdict": "not-ready"}\n')
        before = self.state()
        self.refused(self.close(self.sha), "gives the verdict 'not-ready'")
        self.assertEqual(self.state(), before)

    def test_a_refusal_at_the_close_leaves_no_half_done_move(self):
        later = commit(self.repo, {"src/a.txt": "changed after the review\n"})
        before = self.state()
        self.refused(self.close(later), "not the same in both")
        self.assertEqual(self.state(), before)

    def test_diff_check_names_a_file_changed_after_the_verdict(self):
        def look():
            return self.script("diff_check.py", "HEAD", "TLS-001", "--repo", self.repo)
        commit(self.repo, {"other.txt": "not of the ticket\n"})
        done = look()
        self.assertEqual((done.returncode, "same under its paths" in done.stdout), (0, True), done.stdout + done.stderr)
        commit(self.repo, {"src/a.txt": "changed after the review\n"})
        done = look()
        self.assertEqual((done.returncode, done.stdout.split("CHANGED: ")[-1]), (1, "src/a.txt\n"), done.stdout + done.stderr)


class Sets(unittest.TestCase):
    def test_the_two_sets_are_read_from_the_repository_the_script_is_in(self):
        with tempfile.TemporaryDirectory() as tmp:
            repo, elsewhere = Path(tmp) / "repo", Path(tmp) / "elsewhere"
            script = repo / "agents/orchestrator/workflows/sets_check.py"
            for folder in (script.parent, repo / "docs/learn", repo / "docs/ops", elsewhere):
                folder.mkdir(parents=True)
            shutil.copy(WORKFLOWS / "sets_check.py", script)
            (repo / "docs/ops/README.md").write_text("# Ops\n")
            (repo / "docs/learn/README.md").write_text("# Learn\n\n[into the other](../ops/README.md)\n")
            done = run(sys.executable, "-B", script, cwd=elsewhere, ok=False)
            self.assertEqual(done.returncode, 1, done.stdout + done.stderr)
            self.assertIn("INTO THE OTHER SET: docs/learn/README.md", done.stdout)


if __name__ == "__main__":
    unittest.main()
