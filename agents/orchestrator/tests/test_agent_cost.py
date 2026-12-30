"""python3 -m unittest discover -s agents/orchestrator/tests

agent_cost.py on made-up folders of transcripts: the sums and the weights, a message the stream wrote three
times counted once, the adding-up by ticket, the faults, the session's own transcript and the spending marks,
and that nothing naming a session, an agent or the machine is printed, whatever goes wrong. Also the tokens by
model, the short forms of a label that names several tickets, the note for a call still without a result, and a
message that two files hold."""
import contextlib
import io
import json
import os
import pathlib
import sys
import tempfile
import time
import unittest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))
import agent_cost  # noqa: E402

SESSION = "00000000-aaaa-bbbb-cccc-121212121212"
AGENTS = {"a0feedbeef0000001": "build:TLS-001", "a0feedbeef0000002": "review:TLS-001", "a0feedbeef0000003": "probe"}
OLD = time.time() - 3600


def line(agent, when, message=None, kind="assistant"):
    return json.dumps({"agentId": agent, "sessionId": SESSION, "cwd": "/home/somebody/secret-place", "type": kind,
                       "timestamp": when, "message": message})


def used(identity, model, input_, write, read, output, **more):
    return {"id": identity, "model": model, "role": "assistant",
            "usage": {"input_tokens": input_, "cache_creation_input_tokens": write, "cache_read_input_tokens": read,
                      "output_tokens": output, **more}}


class Case(unittest.TestCase):
    def setUp(self):
        self.folder = pathlib.Path(tempfile.mkdtemp(prefix="hidden-place-"))

    def write(self, agent, text, meta=None, folder=None, age=3600):
        folder = folder or self.folder
        folder.mkdir(parents=True, exist_ok=True)
        transcript = folder / f"agent-{agent}.jsonl"
        transcript.write_text(text, encoding="utf-8")
        os.utime(transcript, (time.time() - age, time.time() - age))
        if meta is not None:
            (folder / f"agent-{agent}.meta.json").write_text(meta if isinstance(meta, str) else json.dumps(meta))
        return transcript

    def run_it(self, *words):
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = agent_cost.main([str(word) for word in words])
        return code, out.getvalue(), err.getvalue()

    def rows(self, *words):
        code, out, err = self.run_it(*words, "--json")
        self.assertEqual(code, 0, err)
        return json.loads(out)

    def no_secret(self, text, *more):
        for secret in (SESSION, *AGENTS, "somebody", "secret-place", "hidden-place", str(self.folder), *more):
            self.assertNotIn(secret, text)


class Counting(Case):
    def setUp(self):
        super().setUp()
        first, second, third = AGENTS
        # the builder: one message written three times by the stream (once per block), and a second message
        self.write(first, "\n".join([
            line(first, "2026-01-01T10:00:00Z", {"role": "user", "content": "build it"}, "user"),
            *[line(first, "2026-01-01T10:00:05Z", used("msg_1", "model-b", 10, 1000, 20000, 300))] * 3,
            line(first, "2026-01-01T10:01:00Z", used("msg_2", "model-b", 5, 0, 30000, 100)),
            "",
        ]), {"description": AGENTS[first], "agentType": "coder", "worktreePath": "/home/somebody/secret-place/wt"})
        self.write(second, line(second, "2026-01-01T10:05:00Z", used("msg_3", "model-s", 1, 200, 4000, 50)) + "\n",
                   {"description": AGENTS[second]})
        # started first, has no label file and no ticket
        self.write(third, line(third, "2026-01-01T09:00:00Z", used("msg_4", "model-h", 2, 0, 0, 4)) + "\n")

    def test_a_repeated_message_counts_once_and_the_weights_are_the_allowances(self):
        rows = {row["label"]: row for row in self.rows(self.folder)}
        build = rows["build:TLS-001"]
        self.assertEqual((build["messages"], build["input_tokens"], build["cache_creation_input_tokens"],
                          build["cache_read_input_tokens"], build["output_tokens"]), (2, 15, 1000, 50000, 400))
        self.assertEqual(build["weighted"], round(15 + 1.25 * 1000 + 0.1 * 50000 + 5 * 400))  # 8,265
        self.assertEqual((build["role"], build["model"]), ("coder", "model-b"))
        self.assertEqual(rows["review:TLS-001"]["weighted"], round(1 + 250 + 400 + 250))
        self.assertEqual(rows["(no label)"]["role"], "(not recorded)")

    def test_of_a_message_written_twice_the_usage_written_last_counts(self):
        self.write("a0feedbeef0000004", "\n".join([line("x", "2026-01-01T11:00:00Z", used("msg_9", "model-b", 1, 0, 0, 10)),
                                                    line("x", "2026-01-01T11:00:01Z", used("msg_9", "model-b", 1, 0, 0, 70))]),
                   {"description": "grows"})
        self.assertEqual({row["label"]: row for row in self.rows(self.folder)}["grows"]["output_tokens"], 70)

    def test_messages_without_an_id_are_each_counted_and_every_model_is_kept(self):
        self.write("a0feedbeef0000005", "\n".join([line("x", "2026-01-01T11:00:00Z", used(None, "model-z", 1, 0, 0, 1)),
                                                    line("x", "2026-01-01T11:00:01Z", used(None, "model-a", 1, 0, 0, 1))]),
                   {"description": "no ids"})
        row = {row["label"]: row for row in self.rows(self.folder)}["no ids"]
        self.assertEqual((row["messages"], row["input_tokens"], row["model"]), (2, 2, "model-a, model-z"))

    def test_rows_stand_in_the_order_the_agents_started_not_in_the_order_of_their_labels(self):
        self.write("a0feedbeef0000000", line("x", "2026-01-01T12:00:00Z", used("msg_8", "model-b", 1, 0, 0, 1)), {"description": "a late one"})
        self.assertEqual([row["label"] for row in self.rows(self.folder)], ["(no label)", "build:TLS-001", "review:TLS-001", "a late one"])

    def test_the_table_ends_with_the_sum_of_all_rows_and_its_parts_by_model(self):
        _, out, _ = self.run_it(self.folder)
        total, parts = [line.split() for line in out.strip().splitlines()[-2:]]
        self.assertEqual((total[0], total[-1]), ("all", f"{8265 + 901 + 22:,}"))
        self.assertEqual((parts[0], parts[1:]), ("other", total[1:]))  # these made-up models are of no family

    def test_transcripts_below_the_folder_count_and_one_reached_twice_counts_once(self):
        below = self.folder / "workflows" / "run-1"
        self.write("a0feedbeef0000006", line("x", "2026-01-01T13:00:00Z", used("msg_7", "model-b", 0, 0, 0, 2)), {"description": "below"}, folder=below)
        once = self.rows(self.folder)
        self.assertEqual(len(once), 4)
        self.assertEqual(self.rows(self.folder, below, self.folder), once)

    def test_several_folders_are_all_counted(self):
        other = pathlib.Path(tempfile.mkdtemp(prefix="hidden-place-"))
        self.write("a0feedbeef0000007", line("x", "2026-01-01T13:00:00Z", used("msg_6", "model-b", 0, 0, 0, 2)), {"description": "elsewhere"}, folder=other)
        self.assertEqual(sorted(row["label"] for row in self.rows(other, self.folder)), ["(no label)", "build:TLS-001", "elsewhere", "review:TLS-001"])

    def test_nothing_that_names_the_session_an_agent_or_the_machine_is_printed(self):
        for words in ([], ["--by-ticket"], ["--json"], ["--by-ticket", "--json"]):
            _, out, err = self.run_it(self.folder, *words)
            self.no_secret(out + err)

    def test_what_plain_masks_and_what_it_leaves(self):
        for text, shown in [
            ("C:\\Users\\somebody\\wt", "(path)"), ("see /root", "see (path)"), ("~/x/y.txt", "(path)"),
            ("-home-somebody-pokeemerald", "(path)"), ("id 80fe733d-22f7", "id (id)"), ("write to a.b@example.org", "write to (address)"),
            ("agent_a0feedbeef0000001x", "(id)"), ("toolu_01JF9abYEyZ", "(id)"),
            # left as they are: words of the work
            ("agent_runner and msg_handler_table", "agent_runner and msg_handler_table"), ("docs/HANDOFF.md", "docs/HANDOFF.md"),
            ("build:TLS-088", "build:TLS-088"), ("input/output 50/50", "input/output 50/50"), ("Pokémon review", "Pokémon review"),
            ("bad \ud800 letter", "bad ? letter"),
        ]:
            self.assertEqual(agent_cost.plain(text), shown, text)

    def test_a_letter_the_screen_cannot_show_is_no_fault(self):
        self.write("a0feedbeef0000008", line("x", "2026-01-01T13:00:00Z", used("msg_5", "model-b", 0, 0, 0, 2)),
                   json.dumps({"description": "bad \ud800 letter, Pokémon TLS-001"}))

        class Ascii(io.StringIO):
            encoding = "ascii"

            def write(self, text):
                text.encode("ascii")  # as a screen that knows only these letters would refuse
                return super().write(text)

        shown = {}
        for words in ("", "--by-ticket", "--json"):
            out, err = Ascii(), io.StringIO()
            with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
                code = agent_cost.main([str(self.folder), *words.split()])
            self.assertEqual((code, err.getvalue()), (0, ""), words)
            shown[words] = out.getvalue()
        self.assertIn("bad ? letter, Pok?mon TLS-001", shown[""])
        self.assertIn("Pok\\u00e9mon", shown["--json"])

    def test_a_reader_that_leaves_early_is_no_fault(self):
        class Gone(io.StringIO):
            def write(self, text):
                raise BrokenPipeError

        err = io.StringIO()
        with contextlib.redirect_stdout(Gone()), contextlib.redirect_stderr(err):
            code = agent_cost.main([str(self.folder)])
        self.assertEqual((code, err.getvalue()), (0, ""))

    def test_a_long_label_is_cut_in_the_table_only_and_its_ticket_is_still_found(self):
        label = "Review the fixes of the first round once more and then again, slowly, line by line, build:TLS-001"
        self.write("a0feedbeef0000008", line("x", "2026-01-01T13:00:00Z", used("msg_5", "model-b", 0, 0, 0, 2)), {"description": label})
        self.assertIn(label, [row["label"] for row in self.rows(self.folder)])
        _, out, _ = self.run_it(self.folder)
        self.assertIn(label[:77] + "...", out)
        self.assertNotIn(label, out)
        rows, _ = agent_cost.read_all([self.folder])
        self.assertEqual({row["label"]: row["agents"] for row in agent_cost.by_ticket(rows, known=["TLS"])}["TLS-001"], 3)

    def test_a_label_is_printed_on_one_line_with_paths_and_ids_masked(self):
        self.write("a0feedbeef0000008", line("x", "2026-01-01T13:00:00Z", used("msg_5", "model-b", 0, 0, 0, 2)),
                   {"description": f"look at /home/somebody/secret-place/x\nfor {SESSION} and a0feedbeef0000008 in docs/HANDOFF.md"})
        code, out, err = self.run_it(self.folder)
        self.assertEqual(code, 0)
        self.no_secret(out + err)
        self.assertIn("look at (path) for (id) and (id) in docs/HANDOFF.md", out)


class ByTicket(Case):
    def setUp(self):
        super().setUp()
        labels = ["build:TLS-001", "review:TLS-001", "fix:TLS-001 (2)", "Review TLS-001 cost script", "recheck:DOC-004",
                  "review:TLS-001,TLS-002", "hash SHA-256", "XTLS-001", "TLS-0012", "probe"]
        for number, label in enumerate(labels):
            self.write(f"a0feedbeef00001{number:02}", line("x", f"2026-01-01T10:{number:02}:00Z", used(f"msg_{number}", "model-b", 0, 0, 0, 1)),
                       {"description": label})
        rows, _ = agent_cost.read_all([self.folder])
        self.sums = {row["label"]: row for row in agent_cost.by_ticket(rows, known=["DOC", "TLS"])}

    def test_a_ticket_gets_every_agent_whose_label_names_it_wherever_in_the_label(self):
        self.assertEqual((self.sums["TLS-001"]["agents"], self.sums["TLS-001"]["output_tokens"], self.sums["TLS-001"]["weighted"]), (4, 4, 20))
        self.assertEqual(self.sums["DOC-004"]["agents"], 1)

    def test_a_label_with_two_tickets_is_not_shared_out(self):
        self.assertEqual(self.sums["(several: TLS-001, TLS-002)"]["agents"], 1)

    def test_what_only_looks_like_a_ticket_is_no_ticket(self):
        self.assertEqual(sorted(self.sums), ["(no ticket)", "(several: TLS-001, TLS-002)", "DOC-004", "TLS-001"])
        self.assertEqual(self.sums["(no ticket)"]["agents"], 4)  # SHA-256, XTLS-001, TLS-0012, probe

    def test_the_letters_come_from_the_tickets_that_exist(self):
        tickets = self.folder / "tickets"
        (tickets / "archive").mkdir(parents=True)
        for name in ("TLS-001-a-title.md", "archive/BAL-014-another.md", "README.md", "BOARD.md", "archive/notes-123-x.md"):
            (tickets / name).write_text("")
        self.assertEqual(agent_cost.prefixes(tickets), ["BAL", "TLS"])
        self.assertTrue(agent_cost.ticket_pattern([]).search("build:ZZZ-123"))  # no tickets at hand: any letters


class Faults(Case):
    def refused(self, *folders, says):
        code, out, err = self.run_it(*folders)
        self.assertEqual((code, out), (1, ""), err)
        self.assertIn(says, err)
        self.assertIn("nothing was counted", err)
        self.no_secret(err, "Traceback", "Errno")
        return err

    def good(self, agent="a0feedbeef0000001"):
        return self.write(agent, line(agent, "2026-01-01T10:00:00Z", used("msg_1", "model-b", 1, 0, 0, 1)) + "\n", {"description": "good"})

    def test_no_folder_an_empty_folder_and_a_name_too_long(self):
        self.refused(self.folder / "not-there", says="folder 1 is not a folder")
        self.refused(self.folder, says="folder 1 holds no agent's transcript")
        self.good()
        self.refused(self.folder, self.folder / ("x" * 300), says="folder 2")

    def test_a_line_that_is_not_json_and_a_last_line_cut_short(self):
        self.write("a0feedbeef0000002", "{ broken\n" + line("x", "2026-01-01T10:00:00Z", used("msg_1", "model-b", 1, 0, 0, 1)) + "\n")
        self.refused(self.folder, says="line 1 of a transcript is not JSON")
        self.write("a0feedbeef0000002", line("x", "2026-01-01T10:00:00Z", used("msg_1", "model-b", 1, 0, 0, 1)) + '\n{"type": "assis')
        self.refused(self.folder, says="cut short: is its run still going?")
        self.write("a0feedbeef0000002", "")
        (self.folder / "agent-a0feedbeef0000002.jsonl").write_bytes('{"a": "é"}'.encode()[:-3])
        self.refused(self.folder, says="cut short")

    def test_a_transcript_that_cannot_be_read(self):
        self.good()
        (self.folder / "agent-a0feedbeef0000009.jsonl").symlink_to(self.folder / "gone")  # a link that leads nowhere
        self.refused(self.folder, says="a transcript cannot be read")

    def test_a_folder_below_that_cannot_be_read_is_a_fault_not_a_gap(self):
        self.good()
        real = os.walk

        def walk(top, onerror=None, **more):  # as os.walk tells of a folder it may not open
            yield from real(top, onerror=onerror, **more)
            onerror(PermissionError(13, "Permission denied", str(self.folder / "workflows")))

        agent_cost.os.walk = walk
        try:
            self.refused(self.folder, says="folder 1, or a folder below it, cannot be read")
        finally:
            agent_cost.os.walk = real

    def test_a_label_file_that_is_a_link_to_nowhere(self):
        transcript = self.good()
        label = transcript.with_name(transcript.name[:-len(".jsonl")] + ".meta.json")
        label.unlink()
        label.symlink_to(self.folder / "gone")
        self.refused(self.folder, says="the label file of a transcript cannot be read")

    def test_a_folder_named_like_a_transcript_is_no_transcript(self):
        self.good()
        (self.folder / "agent-a0feedbeef0000009.jsonl").mkdir()
        self.assertEqual(len(self.rows(self.folder)), 1)

    def test_a_token_count_that_is_no_number(self):
        for bad in ("/home/somebody/secret-place", {"a": 1}):
            self.write("a0feedbeef0000002", line("x", "2026-01-01T10:00:00Z", used("msg_1", "model-b", bad, 0, 0, 1)))
            self.refused(self.folder, says="a token count that is not a number")

    def test_a_label_file_that_is_broken_or_no_object(self):
        for meta in ("{ broken", "[1]"):
            self.write("a0feedbeef0000002", line("x", "2026-01-01T10:00:00Z", used("msg_1", "model-b", 1, 0, 0, 1)), meta)
            self.refused(self.folder, says="the label file of a transcript")

    def test_a_fault_the_script_does_not_know_prints_its_kind_only(self):
        self.good()
        real = agent_cost.read_agent
        agent_cost.read_agent = lambda transcript: (_ for _ in ()).throw(RuntimeError(f"cannot open {transcript}"))
        try:
            self.refused(self.folder, says="a fault this script does not know (RuntimeError)")
        finally:
            agent_cost.read_agent = real

    def test_a_line_separator_inside_a_text_is_no_broken_line(self):
        text = json.dumps({"timestamp": "2026-01-01T10:00:00Z", "note": "one\u2028two\u0085three",
                           "message": used("msg_1", "model-b", 1, 0, 0, 1)}, ensure_ascii=False)
        self.write("a0feedbeef0000002", text, {"description": "separators"})
        self.assertEqual(self.rows(self.folder)[0]["messages"], 1)


class Notes(Case):
    def test_an_agent_without_usage_stands_there_with_0_messages_and_a_note(self):
        self.write("a0feedbeef0000001", "", {"description": "never answered"})
        self.write("a0feedbeef0000002", line("x", "2026-01-01T10:00:00Z", {"role": "user", "content": "hello"}, "user"), {"description": "only asked"})
        code, out, err = self.run_it(self.folder, "--json")
        self.assertEqual(code, 0)
        self.assertEqual([(row["messages"], row["weighted"], row["model"]) for row in json.loads(out)], [(0, 0, "(no message with a model)")] * 2)
        self.assertIn("2 of 2 transcripts hold no message with usage", err)

    def test_a_transcript_written_just_now_is_counted_with_a_note(self):
        self.write("a0feedbeef0000001", line("x", "2026-01-01T10:00:00Z", used("msg_1", "model-b", 1, 0, 0, 1)), age=5)
        self.write("a0feedbeef0000002", line("x", "2026-01-01T10:00:00Z", used("msg_2", "model-b", 1, 0, 0, 1)))
        code, out, err = self.run_it(self.folder)
        self.assertEqual(code, 0)
        self.assertIn("1 of 2 transcripts were written in the last two minutes", err)
        self.assertNotIn("note:", out)

    def test_an_old_run_gets_no_note(self):
        self.write("a0feedbeef0000001", line("x", "2026-01-01T10:00:00Z", used("msg_1", "model-b", 1, 0, 0, 1)))
        self.assertEqual(self.run_it(self.folder)[2], "")

    def test_writes_to_the_one_hour_cache_are_named(self):
        self.write("a0feedbeef0000001", line("x", "2026-01-01T10:00:00Z", used("msg_1", "model-b", 0, 1000, 0, 0,
                   cache_creation={"ephemeral_5m_input_tokens": 600, "ephemeral_1h_input_tokens": 400})))
        code, out, err = self.run_it(self.folder, "--json")
        self.assertEqual((code, json.loads(out)[0]["weighted"]), (0, 1250))
        self.assertIn("400 tokens were written to the one-hour cache", err)
        self.assertIn("low by 300", err)


class Models(Case):
    """The tokens of each model's family, apart."""

    def setUp(self):
        super().setUp()
        for number, (label, models) in enumerate([("build:TLS-001", ["claude-sonnet-9-9"]),
                                                  ("review:TLS-001", ["claude-opus-9-9", "claude-haiku-9-9"]),
                                                  ("probe", ["claude-fable-9"])]):
            self.write(f"a0feedbeef00002{number:02}",
                       "\n".join(line("x", f"2026-01-01T1{number}:00:0{each}Z", used(f"msg_{number}{each}", model, 0, 0, 0, 100 * (each + 1)))
                                 for each, model in enumerate(models)), {"description": label})

    def under(self, out, row):
        """The lines under a row of the table: {family: (messages, output, weighted)}."""
        lines, found = out.splitlines(), {}
        start = next(number for number, text in enumerate(lines) if text.startswith(row))
        for text in lines[start + 1:]:
            if not text.startswith("  "):
                break
            words = text.split()
            found[words[0]] = (words[1], words[-2], words[-1])
        return found

    def test_under_the_sum_stands_a_line_for_each_model(self):
        _, out, _ = self.run_it(self.folder)
        self.assertEqual(self.under(out, "all "), {"sonnet": ("1", "100", "500"), "opus": ("1", "100", "500"),
                                                   "haiku": ("1", "200", "1,000"), "fable": ("1", "100", "500")})
        self.assertEqual([words.split()[0] for words in out.splitlines()[-4:]], ["sonnet", "opus", "haiku", "fable"])
        # the family only: the exact name stands where it stood, in the model column
        self.assertEqual(out.count("claude-sonnet-9-9"), 1)
        self.assertEqual(self.under(out, "build:TLS-001"), {})  # one model: the row is its own part

    def test_json_gives_each_rows_parts_by_model(self):
        rows = {row["label"]: row for row in self.rows(self.folder)}
        self.assertEqual({family: (part["messages"], part["output_tokens"], part["weighted"])
                          for family, part in rows["review:TLS-001"]["models"].items()},
                         {"opus": (1, 100, 500), "haiku": (1, 200, 1000)})
        self.assertEqual(sorted(rows["build:TLS-001"]["models"]), ["sonnet"])

    def test_by_ticket_shows_each_models_part_of_a_tickets_row(self):
        row = {row["label"]: row for row in self.rows(self.folder, "--by-ticket")}["TLS-001"]
        self.assertEqual({family: part["weighted"] for family, part in row["models"].items()}, {"sonnet": 500, "opus": 500, "haiku": 1000})
        _, out, _ = self.run_it(self.folder, "--by-ticket")
        self.assertEqual(self.under(out, "TLS-001"), {"sonnet": ("1", "100", "500"), "opus": ("1", "100", "500"),
                                                      "haiku": ("1", "200", "1,000")})

    def test_the_parts_add_up_to_the_row_to_the_token(self):
        self.write("a0feedbeef0000300", "\n".join([line("x", "2026-01-01T13:00:00Z", used("msg_a", "claude-opus-9", 0, 2, 0, 0)),  # 2.5
                                                    line("x", "2026-01-01T13:00:01Z", used("msg_b", "claude-sonnet-9", 0, 2, 0, 0))]),
                   {"description": "halves"})
        row = {row["label"]: row for row in self.rows(self.folder)}["halves"]
        self.assertEqual((row["weighted"], sum(part["weighted"] for part in row["models"].values())), (5, 5))


class ShortForms(Case):
    """Labels that name several tickets without writing every id in full."""

    def booked(self, label):
        row = {"label": label, "role": "coder", "model": "m", "models": {}, **dict.fromkeys(agent_cost.COUNTS, 1)}
        return agent_cost.by_ticket([row], known=["BUG", "TLS"])[0]["label"]

    def several(self, *numbers):
        return f"(several: {', '.join(f'TLS-{number:03}' for number in numbers)})"

    def test_a_short_form_is_read_as_the_ids_it_names(self):
        for label, numbers in [
            ("review:TLS-097..106", range(97, 107)), ("TLS-097...099", range(97, 100)), ("TLS-097…099", range(97, 100)),
            ("TLS-097 .. 099", range(97, 100)), ("TLS-097..TLS-099", range(97, 100)), ("build:TLS-097-099", range(97, 100)),
            ("TLS-097, 098, 099", [97, 98, 99]), ("TLS-097,098", [97, 98]), ("TLS-097/098", [97, 98]),
            ("TLS-097 + 099", [97, 99]), ("TLS-097 & 099", [97, 99]), ("TLS-097 and 099", [97, 99]),
            ("TLS-097, 099, and 101", [97, 99, 101]), ("fix:TLS-097..099, 101 (2)", [97, 98, 99, 101]),
        ]:
            self.assertEqual(self.booked(label), self.several(*numbers), label)
        self.assertEqual(self.booked("BUG-004, TLS-097/098"), "(several: BUG-004, TLS-097, TLS-098)")

    def test_a_form_that_is_not_read_is_booked_to_no_ticket(self):
        for label in ["TLS-097..99", "TLS-097..1060", "TLS-106..097", "TLS-097-097", "TLS-097..BUG-004",
                      "TLS-097 to 099", "TLS-097 - 099", "TLS-097 -> 099", "TLS-097; 098", "TLS-097 | 098",
                      "TLS-097, 098 through 100"]:
            self.assertEqual(self.booked(label), "(not shared out)", label)

    def test_each_sign_the_opening_text_names_is_not_read_and_any_other_is_not_looked_at(self):
        for sign in [" -> ", "→", " | ", ";", " ~ ", "~", " — ", "—", " - ", " – ", " to ", " through ", " thru "]:
            self.assertEqual(self.booked(f"TLS-097{sign}099"), "(not shared out)", sign)
        for label in ["TLS-097 or 098", "TLS-097 (098)", "TLS-097 -099", "TLS-097- 099", "TLS-097 => 099"]:
            self.assertEqual(self.booked(label), "TLS-097", label)

    def test_a_number_that_is_no_tickets_leaves_the_label_with_its_one(self):
        for label in ["TLS-001 (2)", "TLS-001, 2 fixes", "TLS-001-2", "TLS-001 100 cases", "TLS-001, 50% done",
                      "TLS-001 and 2nd try", "TLS-001, 2026-12-30", "TLS-001 - the draw", "waiting on TLS-001...",
                      "TLS-001 to review", "TLS-001/v2"]:
            self.assertEqual(self.booked(label), "TLS-001", label)


class Waiting(Case):
    """A transcript whose last message is a tool call without a result: its agent may be waiting on it."""

    NOTE = "1 of 1 transcripts end in a tool call with no result: the agent may still be running"

    def said(self, *steps):
        """The notes for one made-up transcript. A step is ("call" or "result", id), ("say" or "ask", words)."""
        lines = []
        for number, (kind, value) in enumerate(steps):
            if kind in ("call", "say"):
                block = {"type": "tool_use", "id": value, "name": "Bash", "input": {}} if kind == "call" else {"type": "text", "text": value}
                # the calls of one test belong to one message, as the stream writes a message's blocks one a line
                message = {**used("msg_c" if kind == "call" else f"msg_{number}", "model-b", 0, 0, 0, 1), "content": [block]}
                lines.append(line("x", f"2026-01-01T10:00:{number:02}Z", message))
            else:
                content = [{"type": "tool_result", "tool_use_id": value, "content": "done"}] if kind == "result" else value
                lines.append(line("x", f"2026-01-01T10:00:{number:02}Z", {"role": "user", "content": content}, "user"))
        self.write("a0feedbeef0000001", "\n".join(lines) + "\n")
        code, _, err = self.run_it(self.folder)
        self.assertEqual(code, 0, err)
        return err

    def test_a_call_without_a_result_is_noted_as_still_running(self):
        self.assertIn(self.NOTE, self.said(("ask", "go"), ("call", "toolu_a")))

    def test_of_several_calls_one_still_without_a_result_is_enough(self):
        self.assertIn(self.NOTE, self.said(("call", "toolu_a"), ("call", "toolu_b"), ("result", "toolu_a")))
        self.assertIn(self.NOTE, self.said(("call", "toolu_a"), ("result", "toolu_a"), ("call", "toolu_b")))

    def test_an_answered_call_and_a_call_left_behind_get_no_note(self):
        for steps in [(("call", "toolu_a"), ("result", "toolu_a")),
                      (("call", "toolu_a"), ("call", "toolu_b"), ("result", "toolu_b"), ("result", "toolu_a")),
                      (("call", "toolu_a"), ("result", "toolu_a"), ("say", "done")),
                      (("call", "toolu_a"), ("say", "done")),
                      (("call", "toolu_a"), ("ask", "[stopped]"))]:
            self.assertEqual(self.said(*steps), "", steps)

    def test_one_written_just_now_is_noted_once(self):
        self.write("a0feedbeef0000001", line("x", "2026-01-01T10:00:00Z", {**used("msg_c", "model-b", 0, 0, 0, 1),
                   "content": [{"type": "tool_use", "id": "toolu_a"}]}), age=5)
        err = self.run_it(self.folder)[2]
        self.assertIn("written in the last two minutes", err)
        self.assertNotIn("tool call", err)


class Session(Case):
    """The session's own transcript, beside the folder of its agents."""

    def setUp(self):
        super().setUp()
        self.agents = self.folder / SESSION / "subagents"
        self.own = self.folder / f"{SESSION}.jsonl"
        # one message written three times, its output growing, and a second message
        self.own.write_text("\n".join([
            line("-", "2026-01-01T08:00:00Z", {"role": "user", "content": "start"}, "user"),
            *[line("-", "2026-01-01T08:00:05Z", used("msg_a", "model-o", 10, 1000, 20000, out)) for out in (1, 40, 300)],
            line("-", "2026-01-01T08:01:00Z", used("msg_b", "model-o", 5, 0, 30000, 100)),
            "",
        ]), encoding="utf-8")
        os.utime(self.own, (OLD, OLD))
        self.write("a0feedbeef0000001", line("x", "2026-01-01T10:00:00Z", used("msg_1", "model-b", 0, 0, 0, 100)) + "\n",
                   {"description": "build:TLS-001", "agentType": "coder"}, folder=self.agents)

    def test_its_messages_count_once_in_one_row_and_the_total_adds_up(self):
        rows = self.rows("--session", self.own, self.agents)
        self.assertEqual([row["label"] for row in rows], ["orchestrator", "build:TLS-001"])  # in the order they started
        own = rows[0]
        self.assertEqual((own["role"], own["model"], own["messages"], own["input_tokens"], own["cache_creation_input_tokens"],
                          own["cache_read_input_tokens"], own["output_tokens"], own["weighted"]),
                         ("orchestrator", "model-o", 2, 15, 1000, 50000, 400, 8265))
        code, out, err = self.run_it(self.agents, "--session", self.own)
        self.assertEqual((code, err), (0, ""))
        self.assertEqual(out.strip().splitlines()[-1].split()[-1], f"{8265 + 500:,}")

    def test_it_can_be_counted_alone(self):
        self.assertEqual([(row["label"], row["weighted"]) for row in self.rows("--session", self.own)], [("orchestrator", 8265)])

    def test_by_ticket_it_stays_apart_and_is_no_agent(self):
        rows = {row["label"]: row for row in self.rows(self.agents, "--session", self.own, "--by-ticket")}
        self.assertEqual({label: (row["agents"], row["weighted"]) for label, row in rows.items()},
                         {"TLS-001": (1, 500), "orchestrator": (0, 8265)})

    def test_an_agent_labelled_orchestrator_is_still_an_agent(self):
        self.write("a0feedbeef0000002", line("x", "2026-01-01T11:00:00Z", used("msg_2", "model-b", 0, 0, 0, 1)),
                   {"description": "orchestrator"}, folder=self.agents)
        rows = {row["label"]: row for row in self.rows(self.agents, "--by-ticket")}
        self.assertEqual((sorted(rows), rows["(no ticket)"]["agents"]), (["(no ticket)", "TLS-001"], 1))

    def test_a_last_line_cut_short_refuses_the_count_as_for_an_agent(self):
        with self.own.open("a", encoding="utf-8") as handle:
            handle.write('{"type": "assis')
        for words in (["--session", self.own], [self.agents, "--session", self.own]):
            code, out, err = self.run_it(*words)
            self.assertEqual((code, out), (1, ""), err)
            self.assertIn("cut short: is its run still going?: nothing was counted", err)
            self.no_secret(err)

    def test_a_session_file_that_is_not_there(self):
        code, out, err = self.run_it(self.agents, "--session", self.folder / "gone" / f"{SESSION}.jsonl")
        self.assertEqual((code, out), (1, ""), err)
        self.assertIn("a transcript cannot be read: nothing was counted", err)
        self.no_secret(err)

    def test_a_file_that_is_also_an_agents_transcript_refuses_the_count(self):
        agent = self.agents / "agent-a0feedbeef0000001.jsonl"
        linked = self.folder / "linked.jsonl"
        linked.symlink_to(agent)
        for file in (agent, linked):
            code, out, err = self.run_it("--session", file, self.agents)
            self.assertEqual((code, out), (1, ""), err)
            self.assertIn("also an agent's transcript in a FOLDER: it would be counted twice: nothing was counted", err)
            self.no_secret(err)
        self.assertEqual([row["weighted"] for row in self.rows("--session", agent)], [500])  # by itself it is reached once

    def test_a_second_session_is_refused_not_dropped(self):
        err = io.StringIO()
        with contextlib.redirect_stderr(err), self.assertRaises(SystemExit) as end:
            agent_cost.main(["--session", str(self.own), "--session", str(self.own)])
        self.assertEqual(end.exception.code, 2)
        self.assertIn("give --session once: it takes one file", err.getvalue())
        self.no_secret(err.getvalue())

    def test_nothing_that_names_the_session_or_the_machine_is_printed(self):
        for words in ([], ["--by-ticket"], ["--json"], ["--marks"]):
            code, out, err = self.run_it(self.agents, "--session", self.own, *words)
            self.assertEqual(code, 0, err)
            self.no_secret(out + err)

    def test_neither_a_folder_nor_a_session_is_refused(self):
        err = io.StringIO()
        with contextlib.redirect_stderr(err), self.assertRaises(SystemExit) as end:
            agent_cost.main(["--marks"])
        self.assertEqual(end.exception.code, 2)
        self.assertIn("give a FOLDER, or --session FILE, or both", err.getvalue())


class Marks(Case):
    """--marks, with made-up marks in a made-up settings file."""

    def setUp(self):
        super().setUp()
        self.own = self.write("own", line("-", "2026-01-01T08:00:00Z", used("msg_a", "model-o", 0, 0, 0, 200)))  # 1,000
        real = agent_cost.MARKS_FILE
        self.addCleanup(setattr, agent_cost, "MARKS_FILE", real)
        agent_cost.MARKS_FILE = self.folder / "resources.yaml"

    def marks(self, text):
        agent_cost.MARKS_FILE.write_text(f"spending:\n  marks: {text}\n", encoding="utf-8")

    def last(self, *words):
        code, out, err = self.run_it("--session", self.own, "--marks", *words)
        self.assertEqual((code, err), (0, ""))
        return out.strip().splitlines()[-1]

    def test_the_passed_marks_and_the_next_one_are_named(self):
        for marks, says in [
            ("[1500, 3000]", "passed: none; the next, 1,500, is 500 away"),
            ("[3000, 500, 1000, 1500]", "passed: 500, 1,000; the next, 1,500, is 500 away"),  # a mark reached is passed
            ("[500, 900]", "passed: 500, 900; there is no further mark"),
        ]:
            self.marks(marks)
            self.assertEqual(self.last(), f"marks: the total is 1,000; {says}", marks)

    def test_the_total_is_that_of_all_rows(self):
        self.write("a0feedbeef0000001", line("x", "2026-01-01T10:00:00Z", used("msg_1", "model-b", 0, 0, 0, 100)),
                   folder=self.folder / "agents")
        self.marks("[1200, 2000]")
        for words in ([], ["--by-ticket"]):
            self.assertEqual(self.last(self.folder / "agents", *words),
                             "marks: the total is 1,500; passed: 1,200; the next, 2,000, is 500 away")

    def test_the_marks_are_held_against_the_plans_count_of_the_one_hour_cache(self):
        self.write("a0feedbeef0000001", line("x", "2026-01-01T10:00:00Z", used("msg_1", "model-b", 0, 400, 0, 0,
                   cache_creation={"ephemeral_1h_input_tokens": 400})), folder=self.folder / "agents")  # 500, and 300 more at 2
        self.marks("[1600, 2000]")
        says = ("marks: the total is 1,800 with the one-hour cache at 2, as the plan counts it (the rows add up to 1,500); "
                "passed: 1,600; the next, 2,000, is 200 away")
        for words in ([], ["--by-ticket"], ["--json"]):
            code, out, err = self.run_it("--session", self.own, self.folder / "agents", "--marks", *words)
            self.assertEqual(code, 0, err)
            self.assertIn(says, (err if words == ["--json"] else out).splitlines())

    def test_with_json_the_line_goes_beside_the_rows_not_into_them(self):
        self.marks("[1500]")
        code, out, err = self.run_it("--session", self.own, "--marks", "--json")
        self.assertEqual((code, json.loads(out)[0]["weighted"]), (0, 1000))
        self.assertEqual(err, "marks: the total is 1,000; passed: none; the next, 1,500, is 500 away\n")

    def test_no_marks_are_said_plainly(self):
        self.marks("[]")
        self.assertEqual(self.last(), "marks: none are set (spending.marks in agents/config/resources.yaml is empty); the total is 1,000")

    def test_marks_that_cannot_be_read_refuse_the_count(self):
        for text in (None, "spending:\n  approved: false\n", "spending:\n  marks: 500\n", "spending:\n  marks: [many]\n",
                     "spending:\n  marks: [-5]\n", "spending: [\n"):
            if text is not None:
                agent_cost.MARKS_FILE.write_text(text, encoding="utf-8")
            code, out, err = self.run_it("--session", self.own, "--marks")
            self.assertEqual((code, out), (1, ""), text)
            self.assertIn("spending.marks in agents/config/resources.yaml cannot be read", err)
            self.assertIn("nothing was counted", err)
            self.no_secret(err)

    def test_the_repositorys_own_settings_can_be_read(self):
        agent_cost.MARKS_FILE = pathlib.Path(agent_cost.__file__).resolve().parent.parent / "config" / "resources.yaml"
        self.assertIsInstance(agent_cost.read_marks(), list)


class Repeated(Case):
    """A message that two files hold, as an agent that was asked again leaves it, counts once for the whole count."""

    def said(self, *identities, **more):
        """A transcript of one message per identity, each weighing 500."""
        return "\n".join(line("x", f"2026-01-01T10:00:{number:02}Z", used(identity, "model-b", 0, 0, 0, 100, **more))
                         for number, identity in enumerate(identities)) + "\n"

    def asked_again(self):
        """One agent's two transcripts, which share three messages: the first under a run, the longer one above it."""
        meta = {"description": "build:TLS-001", "agentType": "coder"}
        self.write("a0feedbeef0000001", self.said("msg_1", "msg_2", "msg_3"), meta, folder=self.folder / "workflows" / "run-1")
        self.write("a0feedbeef0000001", self.said("msg_1", "msg_2", "msg_3", "msg_4"), meta)

    def test_shared_messages_count_once_with_and_without_by_ticket_and_marks(self):
        self.asked_again()
        real = agent_cost.MARKS_FILE
        self.addCleanup(setattr, agent_cost, "MARKS_FILE", real)
        agent_cost.MARKS_FILE = self.folder / "resources.yaml"
        agent_cost.MARKS_FILE.write_text("spending:\n  marks: [3000]\n", encoding="utf-8")
        for words in ([], ["--by-ticket"], ["--marks"], ["--by-ticket", "--marks"]):
            code, out, err = self.run_it(self.folder, *words)
            self.assertEqual((code, err), (0, ""), words)
            total = next(text for text in out.splitlines() if text.startswith("all "))
            self.assertTrue(total.endswith("  2,000  (left out as repeated: 3 messages in 1 file)"), total)
            if "--marks" in words:
                self.assertEqual(out.splitlines()[-1], "marks: the total is 2,000; passed: none; the next, 3,000, is 1,000 away")
        code, out, err = self.run_it(self.folder, "--by-ticket", "--json")
        self.assertEqual([(row["label"], row["messages"], row["weighted"]) for row in json.loads(out)], [("TLS-001", 4, 2000)])
        self.assertEqual((code, err), (0, "note: left out as repeated: 3 messages in 1 file\n"))

    def test_the_file_first_in_the_order_of_the_paths_keeps_the_message_however_the_folders_are_given(self):
        first, second = self.folder / "a", self.folder / "b"
        self.write("a0feedbeef0000001", self.said("msg_1"), {"description": "first by path"}, folder=first)
        self.write("a0feedbeef0000002", self.said("msg_1", "msg_2"), {"description": "second by path"}, folder=second)
        for folders in ((first, second), (second, first)):
            self.assertEqual({row["label"]: row["messages"] for row in self.rows(*folders)},
                             {"first by path": 1, "second by path": 1}, folders)

    def test_the_first_copy_keeps_its_numbers_also_when_a_later_one_is_larger_and_the_model_stays_named(self):
        for number, model, output in ((1, "model-b", 10), (2, "model-s", 100)):
            self.write(f"a0feedbeef000000{number}", line("x", "2026-01-01T10:00:00Z", used("msg_1", model, 0, 0, 0, output)),
                       {"description": f"copy {number}"})
        rows = {row["label"]: row for row in self.rows(self.folder)}
        self.assertEqual([(row["messages"], row["weighted"]) for _, row in sorted(rows.items())], [(1, 50), (0, 0)])
        self.assertEqual((rows["copy 2"]["model"], rows["copy 2"]["models"]), ("model-s", {}))

    def test_a_transcript_left_with_nothing_keeps_its_row_and_is_not_called_empty(self):
        self.asked_again()
        code, out, err = self.run_it(self.folder, "--json")
        self.assertEqual(sorted((row["messages"], row["weighted"], row["model"]) for row in json.loads(out)),
                         [(0, 0, "model-b"), (4, 2000, "model-b")])
        self.assertNotIn("no message with usage", err)

    def test_the_session_file_is_read_before_the_agents(self):
        own = self.folder / "own.jsonl"
        own.write_text(self.said("msg_1"), encoding="utf-8")
        os.utime(own, (OLD, OLD))
        self.write("a0feedbeef0000001", self.said("msg_1", "msg_2"), {"description": "forked"}, folder=self.folder / "agents")
        rows = {row["label"]: row["weighted"] for row in self.rows(self.folder / "agents", "--session", own)}
        self.assertEqual(rows, {"orchestrator": 500, "forked": 500})

    def test_every_further_copy_is_left_out_and_its_one_hour_cache_with_it(self):
        for number in (1, 2, 3):
            self.write(f"a0feedbeef000000{number}", line("x", "2026-01-01T10:00:00Z", used("msg_1", "model-b", 0, 400, 0, 0,
                       cache_creation={"ephemeral_1h_input_tokens": 400})))
        code, out, err = self.run_it(self.folder, "--json")
        self.assertEqual(sum(row["weighted"] for row in json.loads(out)), 500)
        self.assertIn("400 tokens were written to the one-hour cache", err)
        self.assertIn("left out as repeated: 2 messages in 2 files", err)

    def test_messages_without_an_id_and_different_messages_are_all_counted(self):
        self.write("a0feedbeef0000001", self.said(None, "msg_1"), {"description": "one"})
        self.write("a0feedbeef0000002", self.said(None, "msg_2"), {"description": "two"})
        code, out, err = self.run_it(self.folder)
        self.assertEqual((code, err), (0, ""))
        self.assertEqual({row["label"]: row["messages"] for row in self.rows(self.folder)}, {"one": 2, "two": 2})
        self.assertNotIn("repeated", out)


if __name__ == "__main__":
    unittest.main()
