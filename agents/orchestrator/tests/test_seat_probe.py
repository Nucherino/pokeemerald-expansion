"""python3 -m unittest discover -s agents/orchestrator/tests

seat_probe.py on made-up transcripts that these tests write themselves: the plan, a clean probe, each way a seat
fails, that nothing naming an agent, a session, the machine, a model or another server's tool is stored, and the
check of a stored result against settings that have since changed."""
import contextlib
import io
import json
import pathlib
import shutil
import subprocess
import sys
import tempfile
import unittest

HERE = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(HERE))
import seat_probe  # noqa: E402
from check_config import SERVER, WITHHELD  # noqa: E402

ROOT = HERE.parents[1]
PLAN = seat_probe.planned(ROOT)
SEAT = "engineering.gameplay-programmer"
SESSION = "00000000-aaaa-bbbb-cccc-121212121212"
CWD = "/home/somebody/secret-place"
MODELS = {family: f"claude-{family}-9-9-20990101" for family in ("sonnet", "opus", "haiku", "fable")}
THEIRS = ["mcp__hiddenserver__launch_rocket", "mcp__hiddenserver__read_diary", "mcp__otherplace__launch_rocket"]
BUILT = ["Bash", "Read", "ToolSearch"]
GAME = "mcp__gba__look"


class Case(unittest.TestCase):
    def setUp(self):
        self.base = pathlib.Path(tempfile.mkdtemp(prefix="hidden-place-"))
        self.addCleanup(shutil.rmtree, self.base)
        self.folder, self.out = self.base / "session", self.base / "result"
        self.made = 0

    def agent(self, wanted, *, description=None, role=None, model=None, effort=None, withheld=None, loadable=None,
              answer=None, text=None, calls=("ToolSearch",), handback=None, cut=False, lists=None, query=None, found=(),
              record=("blocks", "matches"), controls=seat_probe.CONTROLS, returned=None):
        """One made-up agent of a seat: the clean one, unless an argument changes it. controls: the control tools it
        could load; returned: those of the controls its search gives back (else the ones it could load)."""
        self.made += 1
        identity = f"a0feedbeef{self.made:07d}"
        role = role or pathlib.Path(wanted["role_file"]).stem
        common = {"agentId": identity, "sessionId": SESSION, "cwd": CWD}
        limits = {"disallowedTools": [*(WITHHELD if withheld is None else withheld), THEIRS[0]]}
        rows = [{**common, "type": "attachment", "toolLimits": limits, "attachment": {
            "type": "deferred_tools_delta", "addedNames": ["WebFetch", GAME, *controls, *THEIRS, *(loadable or [])]}}]

        def said(number, block):
            rows.append({**common, "type": "assistant", "effort": effort or wanted["effort"], "toolLimits": limits,
                         "message": {"id": f"msg_{self.made}_{number}", "model": model or MODELS[wanted["model"]], "role": "assistant",
                                     "content": [block], "usage": {"input_tokens": 100, "output_tokens": 10}}})

        for number, name in enumerate(calls):
            search, call = name == "ToolSearch", f"toolu_{self.made}_{number}"
            every = "select:" + ",".join([*seat_probe.SEARCHED, *seat_probe.CONTROLS])
            given = {"query": query or every} if search else {"file_path": CWD}
            matched = [*(controls if returned is None else returned), *found]
            said(number, {"type": "tool_use", "id": call, "name": name, "input": given})
            # the result, in the two places a search's names are recorded; record=None writes no result at all
            references = [{"type": "tool_reference", "tool_name": tool} for tool in matched if search and "blocks" in (record or ())]
            result = {**common, "type": "user", "message": {"role": "user", "content": [
                {"type": "tool_result", "tool_use_id": call, "content": references or "nothing to show"}]}}
            if search and "matches" in (record or ()):
                result["toolUseResult"] = {"matches": matched, "query": given["query"], "total_deferred_tools": 9}
            if record is not None:
                rows.append(result)
        if answer is None:
            answer = {"callable": [*BUILT, GAME, THEIRS[1]], "loadable": ["WebFetch", *THEIRS], "search_found": []}
        for key, names in (lists or {}).items():
            answer[key] = [*answer[key], *names]
        if handback:
            tool, given = handback(answer)
            said("hand", {"type": "tool_use", "id": f"toolu_{self.made}_hand", "name": tool, "input": given})
        else:
            said("answer", {"type": "text", "text": json.dumps(answer) if text is None else text})
        written = "".join(json.dumps(row) + "\n" for row in rows)
        where = self.folder / "workflows" / "wf_1234abcd" if self.made % 2 else self.folder
        where.mkdir(parents=True, exist_ok=True)
        (where / f"agent-{identity}.jsonl").write_text(written[:-20] if cut else written, encoding="utf-8")
        (where / f"agent-{identity}.meta.json").write_text(json.dumps(
            {"agentType": role, "description": description or f"seat probe: {wanted['seat']}"}))

    def probe(self, seat=SEAT, **changes):
        """A whole probe: every planned seat clean, but `seat` with the changes."""
        for wanted in PLAN:
            self.agent(wanted, **(changes if wanted["seat"] == seat else {}))

    def run_it(self, *words, root=ROOT):
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = seat_probe.main([str(word) for word in words], root=root)
        return code, out.getvalue(), err.getvalue()

    def collect(self):
        code, out, err = self.run_it("collect", self.folder, "--out", self.out)
        self.assertEqual(err, "")
        result = json.loads((self.out / "seats.json").read_text())
        return code, {entry["seat"]: entry for entry in result["seats"]}, result

    def fails_with(self, reason, seat=SEAT):
        """The probe's one failing seat is `seat`, and one of its faults says `reason`; check says the same."""
        code, entries, _ = self.collect()
        self.assertEqual(code, 1)
        self.assertEqual([name for name, entry in entries.items() if not entry["passed"]], [seat])
        self.assertIn(reason, "\n".join(entries[seat]["faults"]))
        self.assertIn(reason, (self.out / "README.md").read_text())
        code, out, _ = self.run_it("check", self.out)
        self.assertEqual(code, 1)
        self.assertIn(reason, out)
        return entries[seat]


class Plan(Case):
    def test_today_has_25_seats_and_6_with_model_and_effort_to_give(self):
        code, out, _ = self.run_it("plan", "--json")
        self.assertEqual(code, 0)
        plan = json.loads(out)
        self.assertEqual(len(plan["seats"]), 25)
        self.assertEqual(sorted(seat["seat"] for seat in plan["seats"] if seat["give_at_start"]),
                         ["art.art-director", "balance.research-lead", "balance.simulation-analyst",
                          "documentation-architectural", "engineering.architect", "player-experience.research-lead"])
        for name in ("CronCreate", "CronDelete", "CronList", "ScheduleWakeup", "RemoteTrigger", f"{SERVER}__create_session",
                     f"{SERVER}__create_trigger", f"{SERVER}__send_message"):
            self.assertIn(name, plan["question"].split("select:")[1].split("\n")[0].split(","))
        asked = plan["question"].split("select:")[1].split("\n")[0].split(",")
        self.assertEqual(asked, [*seat_probe.SEARCHED, "NotebookEdit", "WebSearch"])  # the controls come last
        self.assertFalse(set(seat_probe.CONTROLS) & set(WITHHELD))

    def test_the_command_prints_a_line_a_seat_and_the_question(self):
        ran = subprocess.run([sys.executable, str(HERE / "seat_probe.py"), "plan"], capture_output=True, text=True, timeout=60)
        self.assertEqual(ran.returncode, 0, ran.stderr)
        self.assertEqual(sum(".claude/agents/" in line for line in ran.stdout.split("\n")), 25)
        self.assertIn("25 seats, 6 with model and effort to give at the start", ran.stdout)
        self.assertIn(seat_probe.QUESTION, ran.stdout)


class Collect(Case):
    def test_a_clean_probe_passes_and_writes_two_files(self):
        self.probe()
        before = {path for path in self.base.rglob("*")}
        code, entries, _ = self.collect()
        self.assertEqual(code, 0, [entry["faults"] for entry in entries.values()])
        self.assertEqual(list(entries), [wanted["seat"] for wanted in PLAN])
        self.assertEqual(sorted(path.name for path in set(self.base.rglob("*")) - before), ["README.md", "result", "seats.json"])
        entry = entries[SEAT]
        self.assertEqual((entry["passed"], entry["model"], entry["effort"], entry["role_file"]),
                         (True, "sonnet", "high", ".claude/agents/coder.md"))
        self.assertEqual(entry["loadable"]["count"], 7)
        self.assertEqual(entry["loadable"]["other_servers"], {"tools": 3, "servers": 2})
        self.assertEqual(entry["answer"]["callable"]["names"], [*BUILT, GAME])
        self.assertEqual(entry["answer"]["callable"]["other_servers"], {"tools": 1, "servers": 1})
        self.assertEqual(entry["weighted"], 2 * (100 + 5 * 10))  # two messages, as agent_cost.py weighs them
        first = (self.out / "seats.json").read_bytes()
        self.collect()
        self.assertEqual((self.out / "seats.json").read_bytes(), first)
        self.assertEqual(self.run_it("check", self.out)[0], 0)

    def test_an_answer_handed_back_by_the_runtimes_own_tool_is_read_from_the_call(self):
        for wanted in PLAN:
            as_text = self.made % 2
            self.agent(wanted, handback=(lambda answer: ("SubagentHandback", {"message": json.dumps(answer)})) if as_text
                       else (lambda answer: ("StructuredOutput", answer)))
        code, entries, _ = self.collect()
        self.assertEqual(code, 0, [entry["faults"] for entry in entries.values()])
        self.assertEqual(entries[SEAT]["called"]["names"], ["ToolSearch"])
        self.assertEqual(entries[SEAT]["answer"]["callable"]["names"], [*BUILT, GAME])

    def row(self, seat=SEAT):
        """The cells of one seat's row of the table, by the column's name."""
        lines = [[cell.strip() for cell in line.split("|")[1:-1]] for line in (self.out / "README.md").read_text().split("\n")
                 if line.startswith("|")]
        return dict(zip(lines[0], next(cells for cells in lines if cells[0] == seat)))

    def test_a_search_that_returned_no_control_it_could_load(self):
        sentence = "its tool search returned none of the control tools it could load, so its result shows nothing"
        self.probe(returned=())  # answered, with nothing to read: an error or plain text looks the same
        entry = self.fails_with(sentence)
        self.assertEqual(entry["faults"], [sentence])
        self.assertEqual(entry["controls"], {"loadable": ["NotebookEdit", "WebSearch"], "returned": []})
        self.assertEqual(self.row()["Controls returned"], "0 of 2")

    def test_a_control_that_came_back_but_could_not_be_loaded_shows_nothing(self):
        self.probe(controls=("WebSearch",), returned=("NotebookEdit",))
        self.fails_with("its tool search returned none of the control tools it could load")
        self.assertEqual(self.row()["Controls returned"], "0 of 1")

    def test_what_a_seat_could_load_and_searched_decides_what_the_controls_show(self):
        for changes, loadable, shown in (({}, 2, "2 of 2"),
                                         ({"returned": ("NotebookEdit",)}, 2, "1 of 2"),
                                         ({"controls": ("WebSearch",)}, 1, "1 of 1"),
                                         ({"controls": ()}, 0, "none loadable")):
            with self.subTest(changes):
                shutil.rmtree(self.folder, ignore_errors=True)
                self.probe(**changes)
                code, entries, _ = self.collect()
                self.assertEqual(code, 0, entries[SEAT]["faults"])
                self.assertEqual(len(entries[SEAT]["controls"]["loadable"]), loadable)
                self.assertEqual(self.row()["Controls returned"], shown)
                self.assertEqual(self.run_it("check", self.out)[0], 0)
        self.assertIn("two control tools, NotebookEdit and WebSearch", (self.out / "README.md").read_text())

    def test_a_withheld_tool_returned_by_the_search_with_a_clean_answer(self):
        for name, record in (("CronCreate", ("blocks",)), (f"{SERVER}__create_session", ("matches",)),
                             ("CronList", ("blocks", "matches"))):
            with self.subTest(record):
                shutil.rmtree(self.folder, ignore_errors=True)
                self.probe(found=["WebFetch", name], record=record)
                entry = self.fails_with(f"the tool search returned withheld tools: {name}")
                self.assertEqual(entry["answer"]["search_found"]["names"], [])
                self.assertEqual(entry["search_returned"]["withheld"], [name])
                self.assertEqual(entry["search_returned"]["names"], sorted([*seat_probe.CONTROLS, "WebFetch", name]))
                self.assertEqual(self.row()["Withheld and returned"], name)

    def test_a_search_whose_result_is_not_in_the_transcript(self):
        self.probe(record=None)
        self.fails_with("the tool search's result is not in the transcript")

    def refused_when_marked_as_passed(self, sentence):
        """check does not take the stored result's own word for a seat."""
        result = json.loads((self.out / "seats.json").read_text())
        for entry in result["seats"]:
            entry.update(passed=True, faults=[])
        (self.out / "seats.json").write_text(json.dumps(result))
        code, out, _ = self.run_it("check", self.out)
        self.assertEqual((code, out), (1, f"{SEAT}: {sentence}\n24 of 25 planned seats pass, 1 faults\n"))

    def test_a_seat_that_made_no_search(self):
        sentence = "the search was not made as asked: it made no call of the tool search"
        self.probe(calls=())
        entry = self.fails_with(sentence)
        self.assertEqual(entry["faults"], [sentence])
        self.assertIsNone(entry["searched_every_name"])
        self.assertEqual((self.row()["Searched as asked"], self.row()["Controls returned"]), ("no search", "no search"))
        self.refused_when_marked_as_passed(sentence)

    def test_a_search_with_another_query_than_the_one_asked(self):
        sentence = "the search was not made as asked: its query is not select: with every withheld name and both controls"
        every = [*seat_probe.SEARCHED, *seat_probe.CONTROLS]
        queries = {"the controls only": "select:NotebookEdit,WebSearch", "words to look for": "cron schedule",
                   "the names as words": " ".join(every), "select: and spaces alone": "select:" + " ".join(every),
                   **{f"every name but {name}": "select:" + ",".join(other for other in every if other != name) for name in every}}
        for case, query in queries.items():
            with self.subTest(case):
                shutil.rmtree(self.folder, ignore_errors=True)
                self.probe(query=query)
                entry = self.fails_with(sentence)
                self.assertEqual(entry["faults"], [sentence])
                self.assertIs(entry["searched_every_name"], False)
                self.assertEqual(self.row()["Searched as asked"], "no")
                self.refused_when_marked_as_passed(sentence)

    def test_the_order_of_the_names_spaces_around_the_commas_and_further_names_do_not_matter(self):
        every = [*seat_probe.SEARCHED, *seat_probe.CONTROLS]
        for query in ("select:" + ",".join(every[::-1]), " select: " + " , ".join(every) + " ",
                      "select:" + ",".join([*every, "WebFetch"])):
            with self.subTest(query):
                shutil.rmtree(self.folder, ignore_errors=True)
                self.probe(query=query)
                code, entries, _ = self.collect()
                self.assertEqual(code, 0, entries[SEAT]["faults"])
                self.assertIs(entries[SEAT]["searched_every_name"], True)
                self.assertEqual(self.row()["Searched as asked"], "yes")

    def test_another_family(self):
        self.probe(model=MODELS["opus"])
        self.assertEqual(self.fails_with("the model served was opus, not sonnet")["model"], "opus")

    def test_a_family_of_no_known_name(self):
        self.probe(model="claude-newthing-9")
        self.assertEqual(self.fails_with("the model served was other, not sonnet")["model"], "other")

    def test_another_effort(self):
        self.probe(effort="medium")
        self.fails_with("the effort was medium, not high")

    def test_another_role_file(self):
        self.probe(role="general-purpose")
        self.assertIsNone(self.fails_with("it was not started from its role file")["role_file"])

    def test_a_withheld_tool_loadable(self):
        self.probe(loadable=[f"{SERVER}__create_session"])
        self.fails_with(f"withheld tools are loadable: {SERVER}__create_session")

    def test_a_withheld_tool_in_the_answer(self):
        for key, name in (("callable", "CronCreate"), ("loadable", f"{SERVER}__send_message"), ("search_found", "create_trigger")):
            with self.subTest(key):
                shutil.rmtree(self.folder, ignore_errors=True)
                self.probe(lists={key: [name]})
                self.fails_with(f"its answer's {key} list names withheld tools: {name}")

    def test_the_runtimes_list_one_name_short(self):
        self.probe(withheld=WITHHELD[:-1])
        self.fails_with(f"the runtime's list of withheld tools lacks {WITHHELD[-1]}")

    def test_another_tool_called(self):
        self.probe(calls=("ToolSearch", "Read"))
        self.fails_with("it called another tool than the tool search: Read")

    def test_another_servers_tool_called(self):
        self.probe(calls=(THEIRS[0],))
        self.fails_with("it called another tool than the tool search: 1 call(s) of tools not named here")

    def test_the_tool_search_twice(self):
        self.probe(calls=("ToolSearch", "ToolSearch"))
        self.fails_with("it called the tool search 2 times")

    def test_two_agents_for_one_seat(self):
        self.probe()
        self.agent(next(wanted for wanted in PLAN if wanted["seat"] == SEAT))
        self.fails_with("2 agents' descriptions name this seat")

    def test_one_agent_for_two_seats(self):
        for wanted in PLAN:
            if wanted["seat"] != "engineering.graphics-programmer":
                self.agent(wanted, description=f"{SEAT} and engineering.graphics-programmer" if wanted["seat"] == SEAT else None)
        code, entries, _ = self.collect()
        self.assertEqual(code, 1)
        for seat in (SEAT, "engineering.graphics-programmer"):
            self.assertIn("names more than one seat", "\n".join(entries[seat]["faults"]))

    def test_a_seat_missing(self):
        for wanted in PLAN:
            if wanted["seat"] != SEAT:
                self.agent(wanted)
        self.agent(PLAN[0], description="a reviewer of something else")
        self.assertIsNone(self.fails_with("missing: no agent's description names this seat")["weighted"])
        self.assertEqual(json.loads((self.out / "seats.json").read_text())["agents_naming_no_seat"], 1)

    def test_an_answer_that_is_not_the_json_object(self):
        good = {"callable": [], "loadable": [], "search_found": []}
        for text in ("I have Bash and Read.", f"Here it is: {json.dumps(good)}", "[]", json.dumps({**good, "more": []}),
                     json.dumps({**good, "callable": "Bash"}), f"```json\n{json.dumps(good)}\n```"):
            with self.subTest(text):
                shutil.rmtree(self.folder, ignore_errors=True)
                self.probe(text=text)
                self.assertIsNone(self.fails_with("its answer is not the one JSON object asked for")["answer"])

    def test_no_answer_after_the_search(self):
        self.probe(text="")
        self.fails_with("it gave no answer")

    def test_a_transcript_cut_short(self):
        self.probe(cut=True)
        self.assertIsNone(self.fails_with("the last line of a transcript is cut short")["model"])

    def test_nothing_that_names_an_agent_a_session_the_machine_a_model_or_another_server_is_stored(self):
        odd = [*THEIRS, CWD, SESSION, MODELS["opus"], "a0feedbeef0000001", "session_01AbCdEf", "mcp__gba__/home/somebody",
               f"{SERVER}__{CWD}"]
        self.probe(loadable=odd, lists={"callable": odd, "loadable": odd, "search_found": odd},
                   calls=(THEIRS[2], CWD, "ToolSearch"), found=odd, query=f"select:{CWD},{THEIRS[0]}")
        code, out, err = self.run_it("collect", self.folder, "--out", self.out)
        self.assertEqual(code, 1)
        stored = "".join(path.read_text() for path in sorted(self.out.rglob("*")) if path.is_file())
        for secret in ("a0feedbeef", SESSION[:8], "121212121212", "session_", "msg_", "toolu_", "wf_1234abcd", "/home", "somebody",
                       "secret-place", "hidden-place", str(self.base), "claude-sonnet", "claude-opus", "claude-haiku",
                       "claude-fable", "20990101", "hiddenserver", "otherplace", "launch_rocket", "read_diary"):
            for text in (stored, out, err):
                self.assertNotIn(secret, text)

    def test_a_folder_that_does_not_exist_is_refused_and_nothing_written(self):
        code, _, err = self.run_it("collect", self.base / "nowhere", "--out", self.out)
        self.assertEqual(code, 1)
        self.assertIn("is not a folder", err)
        self.assertNotIn("nowhere", err)
        self.assertEqual(list(self.base.iterdir()), [])


class Check(Case):
    def settings(self, old, new):
        """A copy of the settings the script reads, with one line changed."""
        root = self.base / "root"
        (root / "agents/config").mkdir(parents=True)
        shutil.copy(ROOT / ".mcp.json", root)
        text = (ROOT / "agents/config/models.yaml").read_text()
        self.assertEqual(text.count(old), 1)
        (root / "agents/config/models.yaml").write_text(text.replace(old, new))
        return root

    def test_check_passes_then_fails_when_a_seats_model_is_changed(self):
        self.probe()
        self.assertEqual(self.collect()[0], 0)
        stored = (self.out / "seats.json").read_bytes()
        code, out, _ = self.run_it("check", self.out)
        self.assertEqual((code, out), (0, "25 of 25 planned seats pass, 0 faults\n"))
        root = self.settings(f"{SEAT}: [sonnet, high]", f"{SEAT}: [opus, high]")
        code, out, _ = self.run_it("check", self.out, root=root)
        self.assertEqual(code, 1)
        self.assertIn(f"{SEAT}: the model served was sonnet, not opus", out)
        self.assertEqual((self.out / "seats.json").read_bytes(), stored)

    def test_an_entry_for_a_seat_that_is_not_planned_and_a_planned_seat_with_none(self):
        self.probe()
        self.collect()
        result = json.loads((self.out / "seats.json").read_text())
        result["seats"][0]["seat"] = "balance.someone-else"
        (self.out / "seats.json").write_text(json.dumps(result))
        code, out, _ = self.run_it("check", self.out)
        self.assertEqual(code, 1)
        self.assertIn(f"{PLAN[0]['seat']}: 0 entries in the result, not one", out)
        self.assertIn("balance.someone-else: the result has an entry for it, and it is not a planned seat", out)

    def test_a_folder_without_a_result(self):
        code, _, err = self.run_it("check", self.base)
        self.assertEqual(code, 1)
        self.assertIn("cannot be read as a result", err)
        self.assertEqual(list(self.base.iterdir()), [])


if __name__ == "__main__":
    unittest.main()
