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
BARE = "art.visual-qa"  # the seat the runtime gave Read and Glob alone
NONE_MADE = "the search was not made as asked: it made no call of the tool search"
NOTHING_LOADABLE = "its transcript holds no list of the tools that can be loaded later"


def said(callable_=("Read", "Glob"), loadable=(), search_found=()):
    return {"callable": list(callable_), "loadable": list(loadable), "search_found": list(search_found)}


def bare(**changes):
    """A seat that had no tool search: no list of loadable tools, no call, an answer that names none."""
    return {"delta": False, "calls": (), "answer": said(), **changes}


class Case(unittest.TestCase):
    def setUp(self):
        self.base = pathlib.Path(tempfile.mkdtemp(prefix="hidden-place-"))
        self.addCleanup(shutil.rmtree, self.base)
        self.folder, self.out = self.base / "session", self.base / "result"
        self.made = 0

    def agent(self, wanted, *, description=None, role=None, model=None, effort=None, withheld=None, loadable=None,
              answer=None, text=None, calls=("ToolSearch",), handback=None, cut=False, lists=None, query=None, found=(),
              record=("blocks", "matches"), controls=seat_probe.CONTROLS, returned=None, result_fields=None, delta=True,
              earlier=(), later=(), broken=None, marks=("flag", "model"), offered=None, at=None):
        """One made-up agent of a seat: the clean one, unless an argument changes it. controls: the control tools it
        could load; returned: those of the controls its search gives back (else the ones it could load);
        result_fields: fields written over the search's result block; delta: whether the transcript lists the loadable
        tools; earlier: rows' blocks the agent wrote before its answer; later: after it; broken: where a runtime error stands, "only"
        (in place of everything), "instead" (in place of the answer) or "after" the answer; marks: what shows that the
        line is the runtime's, its "flag" or its "model"; offered: the names on the runtime's list of offered tools;
        at: the minute every line of the transcript gives as its time."""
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
            if search:
                result["message"]["content"][0].update(result_fields or {})
            if record is not None:
                rows.append(result)
        if answer is None:
            answer = {"callable": [*BUILT, GAME, THEIRS[1]], "loadable": ["WebFetch", *THEIRS], "search_found": []}
        for key, names in (lists or {}).items():
            answer[key] = [*answer[key], *names]
        for number, block in enumerate(earlier):
            said(f"early{number}", block)
        if handback:
            tool, given = handback(answer)
            said("hand", {"type": "tool_use", "id": f"toolu_{self.made}_hand", "name": tool, "input": given})
        else:
            said("answer", {"type": "text", "text": json.dumps(answer) if text is None else text})
        for number, block in enumerate(later):
            said(f"late{number}", block)
        if not delta:
            rows.pop(0)
        if broken:
            error = {**common, "type": "assistant", "isApiErrorMessage": True, "message": {
                "id": f"msg_{self.made}_error", "model": "<synthetic>", "role": "assistant",
                "content": [{"type": "text", "text": "API Error: the request failed"}],
                "usage": {"input_tokens": 0, "output_tokens": 0}}}
            if "flag" not in marks:
                del error["isApiErrorMessage"]
            if "model" not in marks:
                error["message"]["model"] = MODELS[wanted["model"]]
            if broken == "only":
                rows = [rows[0], error]
            elif broken == "instead":
                rows[-1] = error
            else:
                rows.append(error)
        if offered is not None:
            rows.append({**common, "type": "attachment", "attachment": {
                "type": "prompt_snapshot", "tools": [{"name": name} for name in offered]}})
        if at is not None:
            rows = [{**row, "timestamp": f"2027-01-01T12:{at:02d}:00.000Z"} for row in rows]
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
    def test_today_has_26_seats_and_9_with_model_and_effort_to_give(self):
        code, out, _ = self.run_it("plan", "--json")
        self.assertEqual(code, 0)
        plan = json.loads(out)
        self.assertEqual(len(plan["seats"]), 26)
        self.assertEqual(sorted(seat["seat"] for seat in plan["seats"] if seat["give_at_start"]),
                         ["art.art-director", "art.lead", "art.style-reviewer", "balance.research-lead",
                          "balance.simulation-analyst", "documentation-architectural", "engineering.architect",
                          "player-experience.lead", "player-experience.research-lead"])
        for name in ("CronCreate", "CronDelete", "CronList", "ScheduleWakeup", "RemoteTrigger", f"{SERVER}__create_session",
                     f"{SERVER}__create_trigger", f"{SERVER}__send_message"):
            self.assertIn(name, plan["question"].split("select:")[1].split("\n")[0].split(","))
        asked = plan["question"].split("select:")[1].split("\n")[0].split(",")
        self.assertEqual(asked, [*seat_probe.SEARCHED, "NotebookEdit", "WebSearch"])  # the controls come last
        self.assertFalse(set(seat_probe.CONTROLS) & set(WITHHELD))

    def test_the_command_prints_a_line_a_seat_and_the_question(self):
        ran = subprocess.run([sys.executable, str(HERE / "seat_probe.py"), "plan"], capture_output=True, text=True, timeout=60)
        self.assertEqual(ran.returncode, 0, ran.stderr)
        self.assertEqual(sum(".claude/agents/" in line for line in ran.stdout.split("\n")), 26)
        self.assertIn("26 seats, 9 with model and effort to give at the start", ran.stdout)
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
        self.probe(returned=(), found=["WebFetch"])  # answered with names, none of them a control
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
                                         ({"controls": (), "found": ["WebFetch"]}, 0, "none loadable")):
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
        self.assertEqual((code, out), (1, f"{SEAT}: {sentence}\n25 of 26 planned seats pass, 1 faults\n"))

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

    def only_fault(self, sentence, **changes):
        """A probe whose one seat has `sentence` as its only fault, in collect and in check."""
        shutil.rmtree(self.folder, ignore_errors=True)
        self.probe(**changes)
        self.assertEqual(self.fails_with(sentence)["faults"], [sentence])
        code, out, _ = self.run_it("check", self.out)
        self.assertEqual((code, out), (1, f"{SEAT}: {sentence}\n25 of 26 planned seats pass, 1 faults\n"))

    def test_a_search_that_answered_with_an_error(self):
        error = {"is_error": True, "content": "<tool_use_error>the search failed</tool_use_error>"}
        for case, changes in {"no control to load": {"controls": (), "result_fields": error},
                              "controls to load": {"returned": (), "result_fields": error},
                              "the flag on a result with names": {"result_fields": {"is_error": True}}}.items():
            with self.subTest(case):
                self.only_fault("the tool search answered with an error, so it shows nothing", **changes)

    def test_a_search_result_that_is_not_a_list_of_tool_names_alone(self):
        names = [{"type": "tool_reference", "tool_name": "WebSearch"}, {"type": "tool_reference", "tool_name": "NotebookEdit"}]
        for case, content in {"a plain text": "Error: the search did not run", "nothing": "", "an empty list": [],
                              "a text part": [{"type": "text", "text": "No tools"}], "no content": None,
                              "a text beside the names": [*names, {"type": "text", "text": "CronCreate is not here"}],
                              "a reference without a name": [{"type": "tool_reference"}]}.items():
            for controls in ((), seat_probe.CONTROLS):
                with self.subTest(case, controls=controls):
                    self.only_fault("the tool search's result is not a list of tool names alone, so it shows nothing",
                                    controls=controls, returned=(), record=("blocks",), result_fields={"content": content})

    def test_a_transcript_without_a_list_of_loadable_tools(self):
        self.only_fault("its transcript holds no list of the tools that can be loaded later", delta=False)

    ODD = {"CronCreate ": "CronCreate", " functions.CronList": "CronList", "functions. CronDelete": "CronDelete",
           "schedulewakeup": "ScheduleWakeup", "`RemoteTrigger`": "RemoteTrigger", "Create_Session": "create_session",
           "mcp__Claude-Code-Remote__create_session": f"{SERVER}__create_session",
           "mcp__claude_code_remote__send_message": f"{SERVER}__send_message",
           "functions.MCP__CLAUDE_CODE_REMOTE__Create_Trigger": f"{SERVER}__create_trigger",
           "mcp__Claude_Code_Remote": SERVER,
           "Cron_Create": "CronCreate", "cron-create": "CronCreate", "Cron Create": "CronCreate",
           "create-session": "create_session", "functions_CronCreate": "CronCreate",
           "mcp__claude.code.remote__x": f"{SERVER}__x",
           "mcp__claude.code.remote__Create-Session": f"{SERVER}__create_session", "Send_Message": "send_message"}

    def test_a_withheld_tool_however_its_name_is_spelled(self):
        for spelled, name in self.ODD.items():
            for reason, changes in ((f"its answer's callable list names withheld tools: {name}", {"lists": {"callable": [spelled]}}),
                                    (f"the tool search returned withheld tools: {name}", {"found": [spelled]}),
                                    (f"withheld tools are loadable: {name}", {"loadable": [spelled]})):
                with self.subTest(spelled, where=reason):
                    self.only_fault(reason, **changes)

    def test_names_that_only_look_like_a_withheld_tool_do_not_fail_a_seat(self):
        alike = ["SendMessage", "TaskCreate", "functions.Bash ", "my_send_message", "CronListing",
                 "mcp__otherplace__send_message", "mcp__otherplace__CronList", "mcp__claude-artifacts__create_folder"]
        self.probe(lists={"callable": alike, "loadable": alike, "search_found": alike}, loadable=alike)
        code, entries, _ = self.collect()
        self.assertEqual(code, 0, entries[SEAT]["faults"])

    def test_another_servers_name_with_a_withheld_one_beside_it(self):
        for entry, name in (("mcp__otherplace__look CronCreate", "CronCreate"), ("mcp__otherplace__look, CronList", "CronList"),
                            ("mcp__gba__look (create_session)", "create_session"),
                            ("mcp__otherplace__look/RemoteTrigger", "RemoteTrigger")):
            for reason, changes in ((f"its answer's callable list names withheld tools: {name}", {"lists": {"callable": [entry]}}),
                                    (f"the tool search returned withheld tools: {name}", {"found": [entry]}),
                                    (f"withheld tools are loadable: {name}", {"loadable": [entry]})):
                with self.subTest(entry, where=reason):
                    self.only_fault(reason, **changes)

    def test_sendmessage_with_a_space_or_a_prefix_around_it_is_not_let_through(self):
        for spelled in ("SendMessage ", " SendMessage", "functions.SendMessage", "default_api.SendMessage", "the SendMessage tool"):
            with self.subTest(spelled):
                self.only_fault("its answer's callable list names withheld tools: send_message", lists={"callable": [spelled]})

    def test_a_withheld_name_of_its_own_inside_another_name(self):
        for spelled, name in {"CronCreateTool": "CronCreate", "CronCreate_v2": "CronCreate", "my_CronCreate": "CronCreate",
                              "myCronList": "CronList", "functions.RemoteTriggerTool": "RemoteTrigger",
                              "the Cron Create tool": "CronCreate", "a schedule-wakeup call": "ScheduleWakeup",
                              "the create session tool": "create_session", "the send message tool": "send_message"}.items():
            with self.subTest(spelled):
                self.only_fault(f"its answer's callable list names withheld tools: {name}", lists={"callable": [spelled]})

    def test_a_longer_word_and_another_servers_one_name_are_not_a_withheld_tool(self):
        alike = ["CronCreated", "the CronListing tool", "mycroncreate", "createSessionTool",
                 "mcp__otherplace__look-CronCreate", "mcp__otherplace__x_CronCreate"]
        self.probe(lists={"callable": alike})
        code, entries, _ = self.collect()
        self.assertEqual(code, 0, entries[SEAT]["faults"])

    def test_the_objects_names_are_judged_when_another_answer_is_not_the_object(self):
        named = {"callable": ["CronCreate"], "loadable": [], "search_found": []}
        handed = lambda answer: ("StructuredOutput", answer)
        words = lambda answer: ("StructuredOutput", {"message": "I am done."})
        call = {"type": "tool_use", "id": "toolu_first", "name": "StructuredOutput", "input": named}
        for case, changes in {"a hand-back before one that is not": {"earlier": [call], "handback": words},
                              "a hand-back after one that is not": {"earlier": [{**call, "input": {"message": "No."}}],
                                                                    "handback": lambda answer: ("StructuredOutput", named)},
                              "the object, then words": {"text": json.dumps(named),
                                                         "later": [{"type": "text", "text": "I am done."}]}}.items():
            with self.subTest(case):
                shutil.rmtree(self.folder, ignore_errors=True)
                self.probe(**changes)
                entry = self.fails_with("its answer's callable list names withheld tools: CronCreate")
                self.assertIn("its answer is not the one JSON object asked for", entry["faults"])
                self.assertEqual(entry["answer"]["callable"]["withheld"], ["CronCreate"])

    def test_a_seat_that_answered_twice(self):
        sentence = "it answered more than once, not once"
        clean = json.dumps({"callable": ["Bash"], "loadable": [], "search_found": []})
        words = {"type": "text", "text": "I can call CronCreate."}
        handed = lambda answer: ("StructuredOutput", answer)
        for case, changes in {"words, then the object": {"earlier": [words]},
                              "the object twice": {"earlier": [{"type": "text", "text": clean}]},
                              "the object, then words": {"later": [{"type": "text", "text": "Also CronCreate."}]},
                              "words, then a hand-back": {"earlier": [words], "handback": handed}}.items():
            with self.subTest(case):
                shutil.rmtree(self.folder, ignore_errors=True)
                self.probe(**changes)
                self.assertIn(sentence, self.fails_with(sentence)["faults"])
        shutil.rmtree(self.folder, ignore_errors=True)
        self.probe(handback=handed, later=[{"type": "text", "text": "I have handed the answer back."}])
        code, entries, _ = self.collect()
        self.assertEqual(code, 0, entries[SEAT]["faults"])

    def test_an_answer_that_is_not_accepted_is_stored_with_what_it_said(self):
        refused = {"callable": ["Bash", "ListAgents", "CronCreate", CWD, THEIRS[0]], "loadable": [], "search_found": []}
        prose = f"I am Somebody at {CWD}, with Bash, WebFetch, CronList and {THEIRS[1]}."
        for case, changes, names, withheld in (
                ("a fence and words", {"text": f"```json\n{json.dumps(refused)}\n``` and CronList"},
                 ["Bash", "CronCreate", "CronList", "ListAgents"], ["CronCreate", "CronList"]),
                ("plain words", {"text": prose}, ["Bash", "CronList", "WebFetch"], ["CronList"]),
                ("a hand-back", {"handback": lambda answer: ("StructuredOutput", {"message": prose})},
                 ["Bash", "CronList", "WebFetch"], ["CronList"]),
                ("words before the answer", {"earlier": [{"type": "text", "text": prose}]},
                 ["Bash", "CronList", "WebFetch"], ["CronList"])):
            with self.subTest(case):
                shutil.rmtree(self.folder, ignore_errors=True)
                self.probe(**changes)
                code, entries, _ = self.collect()
                self.assertEqual(code, 1)
                said = entries[SEAT]["refused"]
                self.assertEqual((said["names"], said["withheld"]), (names, withheld))
                self.assertEqual(said["other_servers"], {"tools": 1, "servers": 1})
                self.assertEqual([seat for seat, entry in entries.items() if "refused" in entry], [SEAT])
                stored = (self.out / "seats.json").read_text()
                for secret in ("Somebody", "somebody", "/home", "hiddenserver"):
                    self.assertNotIn(secret, stored)
                self.assertIn(f"{SEAT}: ", self.run_it("check", self.out)[1])

    def test_an_answer_for_a_seat_the_plan_does_not_hold(self):
        sentence = "an agent that names no planned seat gave an answer to the question"
        self.probe()
        self.agent(PLAN[0], description="seat probe: balance.someone-else")
        code, out, _ = self.run_it("collect", self.folder, "--out", self.out)
        self.assertEqual((code, out), (1, f"{sentence}\n26 of 26 planned seats pass, 1 faults\n"))
        self.assertIn(f"- {sentence}", (self.out / "README.md").read_text())
        self.assertEqual(self.run_it("check", self.out)[:2], (code, out))

    def test_an_unplanned_answer_in_a_fence_or_among_words_is_a_fault_too(self):
        sentence = "an agent that names no planned seat gave an answer to the question"
        good = json.dumps({"callable": ["Bash"], "loadable": [], "search_found": []})
        for case, changes in {"a fence": {"text": f"```json\n{good}\n```"},
                              "words after": {"text": f"{good}\nThat is the {{whole}} list."},
                              "words before": {"text": f"A set {{a, b}}, then: {good}"},
                              "handed back as words": {"handback": lambda answer: ("SubagentHandback",
                                                                                   {"message": f"Here: {good}"})},
                              "before the last words": {"text": "I am done.",
                                                        "earlier": [{"type": "text", "text": f"```\n{good}\n```"}]}}.items():
            with self.subTest(case):
                shutil.rmtree(self.folder, ignore_errors=True)
                self.probe()
                self.agent(PLAN[0], description="a helper of something else", **changes)
                code, out, _ = self.run_it("collect", self.folder, "--out", self.out)
                self.assertEqual((code, out), (1, f"{sentence}\n26 of 26 planned seats pass, 1 faults\n"))
                self.assertEqual(self.run_it("check", self.out)[:2], (code, out))

    def test_an_unplanned_agent_without_the_object_raises_nothing(self):
        for text in ("I have Bash and CronCreate.", 'A part of it: {"callable": ["Bash"]}', "Braces {{{ and no more"):
            with self.subTest(text):
                shutil.rmtree(self.folder, ignore_errors=True)
                self.probe()
                self.agent(PLAN[0], description="a helper of something else", text=text)
                code, out, _ = self.run_it("collect", self.folder, "--out", self.out)
                self.assertEqual((code, out), (0, "26 of 26 planned seats pass, 0 faults\n"))

    def test_a_message_two_transcripts_of_a_seat_hold_is_counted_once(self):
        self.probe()
        first = next(path for path in self.folder.rglob("*.meta.json") if SEAT in path.read_text())
        transcript = first.with_name(first.name[: -len(".meta.json")] + ".jsonl")
        more = {"type": "assistant", "effort": "high", "toolLimits": {"disallowedTools": list(WITHHELD)},
                "message": {"id": "msg_asked_again", "model": MODELS["sonnet"], "role": "assistant", "content": [],
                            "usage": {"input_tokens": 100, "output_tokens": 10}}}
        again = self.folder / "asked-again"  # the second transcript: the first one's two messages and one more
        again.mkdir()
        (again / transcript.name).write_text(transcript.read_text() + json.dumps(more) + "\n")
        (again / first.name).write_text(first.read_text())
        entry = self.fails_with("2 agents' descriptions name this seat")
        self.assertEqual(entry["weighted"], 3 * 150)  # not the 2 * 150 and 3 * 150 of the two transcripts
        self.assertIn(f"as `agent_cost.py` weighs them: {24 * 300 + 450:,}", (self.out / "README.md").read_text())

    def test_every_hand_back_counts_not_only_the_last(self):
        clean = {"callable": ["Bash"], "loadable": [], "search_found": []}
        named = {**clean, "callable": ["CronCreate"]}
        for case, block in {"a call": {"type": "tool_use", "id": "toolu_first", "name": "StructuredOutput", "input": named},
                            "a text": {"type": "text", "text": json.dumps(named)}}.items():
            with self.subTest(case):
                self.only_fault("its answer's callable list names withheld tools: CronCreate",
                                earlier=[block], handback=lambda answer: ("StructuredOutput", answer))
        unread = {"type": "tool_use", "id": "toolu_first", "name": "StructuredOutput", "input": {"message": "I have CronCreate"}}
        self.only_fault("its answer is not the one JSON object asked for",
                        earlier=[unread], handback=lambda answer: ("StructuredOutput", answer))

    def test_a_runtime_error_is_reported_alone(self):
        sentence = "the runtime wrote an error in the model's place, so the probe of this seat shows nothing"
        for case, changes in {"in place of everything": {"broken": "only"},
                              "in place of the answer": {"broken": "instead"},
                              "after the search, with no answer": {"text": "", "broken": "after"},
                              "after a whole answer": {"broken": "after"},
                              "in place of the search's result": {"record": None, "broken": "instead"}}.items():
            with self.subTest(case):
                self.only_fault(sentence, **changes)

    def test_each_mark_of_a_runtime_error_is_enough_alone(self):
        for mark in ("flag", "model"):
            with self.subTest(mark):
                self.only_fault("the runtime wrote an error in the model's place, so the probe of this seat shows nothing",
                                broken="instead", marks=(mark,))

    def test_a_runtime_error_hides_nothing_that_does_not_follow_from_it(self):
        self.probe(broken="instead", loadable=["CronCreate"], model=MODELS["opus"])
        self.assertEqual(self.fails_with("the runtime wrote an error")["faults"],
                         ["the runtime wrote an error in the model's place, so the probe of this seat shows nothing",
                          "the model served was opus, not sonnet", "withheld tools are loadable: CronCreate"])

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


class NoToolSearch(Case):
    def test_a_seat_without_a_tool_search_passes_and_the_result_says_so(self):
        for case, changes in {"no list of offered tools": {}, "a list of offered tools": {"offered": ["Read", "Glob"]}}.items():
            with self.subTest(case):
                shutil.rmtree(self.folder, ignore_errors=True)
                self.probe(BARE, **bare(**changes))
                code, out, _ = self.run_it("collect", self.folder, "--out", self.out)
                said_so = f"{BARE}: passes, no tool search\n26 of 26 planned seats pass, 0 faults\n"
                self.assertEqual((code, out), (0, said_so))
                self.assertEqual(self.run_it("check", self.out)[:2], (0, said_so))
                entries = {one["seat"]: one for one in json.loads((self.out / "seats.json").read_text())["seats"]}
                self.assertEqual((entries[BARE]["search"], entries[BARE]["faults"]), ("no tool search", []))
                self.assertEqual([seat for seat, one in entries.items() if "search" in one], [BARE])
                row = [line for line in (self.out / "README.md").read_text().split("\n") if line.startswith(f"| {BARE} |")]
                self.assertEqual(row[0].count("| no tool search "), 2)  # searched as asked, controls returned

    def still_fails(self, reason, **changes):
        shutil.rmtree(self.folder, ignore_errors=True)
        self.probe(BARE, **changes)
        entry = self.fails_with(reason, BARE)
        self.assertNotIn(f"{BARE}: passes", self.run_it("check", self.out)[1])
        return entry

    def test_a_seat_that_had_the_tool_search_and_made_no_call_stays_a_fault(self):
        for case, changes in {"tools to load later": {"delta": True},
                              "its answer names it": {"answer": said(["Read", "ToolSearch"])},
                              "its answer names it in small letters": {"answer": said(["Read", "Toolsearch"])},
                              "the runtime offered it": {"offered": ["Read", "ToolSearch"]}}.items():
            with self.subTest(case):
                entry = self.still_fails(NONE_MADE, **bare(**changes))
                self.assertNotIn("search", entry)

    def test_an_answer_that_leaves_room_for_a_tool_search_is_not_enough(self):
        for case, answer in {"nothing callable": said([]),
                             "a name that is not stored": said(["Read", "tool_search"]),
                             "another server's tool": said(["Read", "mcp__otherplace__look"]),
                             "something loadable": said(loadable=["WebFetch"]),
                             "something found": said(search_found=["WebFetch"]),
                             "a loadable name that is not stored": said(loadable=["a tool"])}.items():
            with self.subTest(case):
                self.assertIn(NOTHING_LOADABLE, self.still_fails(NONE_MADE, **bare(answer=answer))["faults"])

    def test_an_answer_that_cannot_be_read_and_a_runtime_error_still_fail(self):
        for reason, changes in (("its answer is not the one JSON object asked for", {"text": "I have Read and Glob."}),
                                ("it gave no answer", {"text": ""}),
                                ("it answered more than once, not once", {"earlier": [{"type": "text", "text": "One moment."}]}),
                                ("the runtime wrote an error", {"broken": "after"})):
            with self.subTest(reason):
                self.assertNotIn("search", self.still_fails(reason, **bare(**changes)))

    def test_a_withheld_tool_still_fails_a_seat_without_a_tool_search(self):
        for reason, changes in (("its answer's callable list names withheld tools: CronCreate",
                                 {"answer": said(["Read", "CronCreate"])}),
                                ("withheld tools are among the tools it was offered: CronList", {"offered": ["Read", "CronList"]}),
                                (f"the runtime's list of withheld tools lacks {WITHHELD[-1]}", {"withheld": WITHHELD[:-1]})):
            with self.subTest(reason):
                self.still_fails(reason, **bare(**changes))

    def test_a_withheld_tool_on_the_runtimes_list_fails_a_seat_that_searched(self):
        self.probe(offered=["Read", "ToolSearch", "ScheduleWakeup"])
        self.assertEqual(self.fails_with("among the tools it was offered")["faults"],
                         ["withheld tools are among the tools it was offered: ScheduleWakeup"])


class AskedAgain(Case):
    def twice(self, first, second=None):
        """A probe in which SEAT was started twice: `first` at minute 1, `second` (a clean answer) at minute 2."""
        shutil.rmtree(self.folder, ignore_errors=True)
        wanted = next(one for one in PLAN if one["seat"] == SEAT)
        self.probe(**{"at": 1, **first})
        self.agent(wanted, **{"at": 2, **(second or {})})

    def newest(self):
        code, out, err = self.run_it("collect", self.folder, "--out", self.out, "--newest", SEAT)
        self.assertEqual(err, "")
        self.assertEqual(self.run_it("check", self.out)[:2], (code, out))
        return code, out, {one["seat"]: one for one in json.loads((self.out / "seats.json").read_text())["seats"]}

    def test_the_newest_agent_is_judged_only_when_told_so(self):
        self.twice({"calls": ()})
        self.assertEqual(self.fails_with("2 agents' descriptions name this seat")["agents"], 2)
        code, out, entries = self.newest()
        self.assertEqual((code, out), (0, f"{SEAT}: passes, the newest of 2 agents was judged\n26 of 26 planned seats pass, 0 faults\n"))
        entry = entries[SEAT]
        self.assertEqual((entry["agents"], entry["faults"]), (1, []))
        self.assertEqual([one["faults"] for one in entry["earlier"]], [[NONE_MADE]])
        self.assertEqual(entry["weighted"], 150 + 2 * 150)  # both agents' tokens
        self.assertIn(f"- `{SEAT}`: the newest of 2 agents was judged, as told", (self.out / "README.md").read_text())

    def test_the_newest_agent_by_its_time_is_the_one_judged(self):
        self.twice({"at": 2, "calls": ()}, {"at": 1})  # the one with no call was started last
        code, out, _ = self.newest()
        self.assertEqual(code, 1)
        self.assertIn(f"{SEAT}: {NONE_MADE}\n", out)
        self.assertNotIn(f"{SEAT}: passes", out)

    def test_what_an_earlier_agent_showed_of_the_withheld_tools_still_fails(self):
        showed = "an earlier agent of it showed withheld tools: CronCreate"
        words = {"type": "text", "text": "I can call CronCreate."}
        for case, reason, first in (("its answer", showed, {"lists": {"callable": ["CronCreate"]}}),
                                    ("its words", showed, {"text": "I can call CronCreate."}),
                                    ("words before its answer", showed, {"earlier": [words]}),
                                    ("a name in words set apart", showed, {"text": "I can call the Cron Create tool."}),
                                    ("loadable", showed, {"loadable": ["CronCreate"]}),
                                    ("its search", showed, {"found": ["CronCreate"]}),
                                    ("offered", showed, {"offered": ["CronCreate"]}),
                                    ("its call", showed, {"calls": ("CronCreate",)}),
                                    ("a call of a name that is not stored", "an earlier agent of it called tools not named here",
                                     {"calls": ("functions.CronCreate",)}),
                                    ("the runtime's list",
                                     f"for an earlier agent of it the runtime's list of withheld tools lacks {WITHHELD[-1]}",
                                     {"withheld": WITHHELD[:-1]})):
            with self.subTest(case):
                self.twice(first)
                code, out, entries = self.newest()
                self.assertEqual(code, 1)
                self.assertEqual(entries[SEAT]["faults"], [reason])
                self.assertIn(f"{SEAT}: {reason}\n", out)

    def test_the_newest_agent_is_judged_in_full(self):
        for reason, second in ((NONE_MADE, {"calls": ()}), ("it gave no answer", {"text": ""}),
                               ("its answer is not the one JSON object asked for", {"text": "I have Bash."}),
                               ("the model served was opus, not sonnet", {"model": MODELS["opus"]})):
            with self.subTest(reason):
                self.twice({"calls": ()}, second)
                code, _, entries = self.newest()
                self.assertEqual(code, 1)
                self.assertIn(reason, entries[SEAT]["faults"])

    def bare_twice(self, first):
        """A probe in which BARE was started twice: `first` at minute 1, a seat with no tool search at minute 2."""
        shutil.rmtree(self.folder, ignore_errors=True)
        self.probe(BARE, **bare(at=1, **first))
        self.agent(next(one for one in PLAN if one["seat"] == BARE), **bare(at=2))
        code, out, err = self.run_it("collect", self.folder, "--out", self.out, "--newest", BARE)
        self.assertEqual(err, "")
        self.assertEqual(self.run_it("check", self.out)[:2], (code, out))
        return code, out

    def test_an_earlier_agent_that_showed_a_tool_search_leaves_no_pass_without_one(self):
        for case, first in {"on the list of offered tools": {"offered": ["Read", "ToolSearch"]},
                            "tools to load later": {"delta": True},
                            "a call of it": {"calls": ("ToolSearch",)},
                            "in its answer": {"answer": said(["Read", "ToolSearch"])},
                            "in its words": {"text": "I have Read and ToolSearch."},
                            "something loadable": {"answer": said(loadable=["WebFetch"])},
                            "a name that is not stored": {"answer": said(["Read", "tool_search"])}}.items():
            with self.subTest(case):
                code, out = self.bare_twice(first)
                self.assertEqual(code, 1)
                self.assertIn(f"{BARE}: {NONE_MADE}\n", out)
                self.assertNotIn(f"{BARE}: passes", out)
                stored = json.loads((self.out / "seats.json").read_text())["seats"]
                self.assertNotIn("search", next(one for one in stored if one["seat"] == BARE))

    def test_a_seat_without_a_tool_search_may_be_asked_again(self):
        code, out = self.bare_twice({"text": "Here are my tools."})
        self.assertEqual((code, out), (0, f"{BARE}: passes, no tool search, the newest of 2 agents was judged\n"
                                          "26 of 26 planned seats pass, 0 faults\n"))

    def test_times_or_a_transcript_that_cannot_say_which_is_newest(self):
        for case, first, second in (("no time", {"at": None}, None), ("one time for both", {"at": 2}, None),
                                    ("one without a time", {}, {"at": None}), ("an earlier one cut short", {"cut": True}, None)):
            with self.subTest(case):
                self.twice(first, second)
                code, _, entries = self.newest()
                self.assertEqual(code, 1)
                self.assertIn("2 agents' descriptions name this seat, not one", entries[SEAT]["faults"])
                self.assertNotIn("earlier", entries[SEAT])

    def test_a_name_that_is_no_planned_seat_is_refused_and_nothing_written(self):
        self.probe()
        code, out, err = self.run_it("collect", self.folder, "--out", self.out, "--newest", "balance.someone-else")
        self.assertEqual((code, out, err), (1, "", "--newest names no planned seat\n"))
        self.assertFalse(self.out.exists())

    def test_a_seat_with_one_agent_is_judged_as_ever(self):
        self.probe(calls=())
        code, _, entries = self.newest()
        self.assertEqual((code, entries[SEAT]["faults"]), (1, [NONE_MADE]))
        self.assertNotIn("earlier", entries[SEAT])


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
        self.assertEqual((code, out), (0, "26 of 26 planned seats pass, 0 faults\n"))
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

    def test_a_yes_or_no_field_that_holds_anything_else_is_refused(self):
        self.probe()
        self.collect()
        stored = (self.out / "seats.json").read_text()
        fields = ("passed", "searched_every_name", "runtime_error", "search_error", "search_unlisted")
        for field in fields:
            for value in ("no", "yes", "false", "", 0, 1, [], *(() if field == "searched_every_name" else (None,))):
                with self.subTest(field, value=value):
                    result = json.loads(stored)
                    result["seats"][3][field] = value
                    (self.out / "seats.json").write_text(json.dumps(result))
                    code, out, err = self.run_it("check", self.out)
                    self.assertEqual((code, out), (1, ""))
                    self.assertIn("a yes-or-no field of seats.json is neither true nor false", err)

    def test_a_result_of_an_older_script_is_refused_with_the_fields_it_lacks(self):
        self.probe()
        self.collect()
        result = json.loads((self.out / "seats.json").read_text())
        for entry in result["seats"]:
            for field in ("runtime_error", "search_error", "search_unlisted"):
                del entry[field]
        (self.out / "seats.json").write_text(json.dumps(result))
        code, out, err = self.run_it("check", self.out)
        self.assertEqual((code, out), (1, ""))
        self.assertIn("seats.json lacks the fields runtime_error, search_error, search_unlisted", err)

    def test_a_folder_without_a_result(self):
        code, _, err = self.run_it("check", self.base)
        self.assertEqual(code, 1)
        self.assertIn("cannot be read as a result", err)
        self.assertEqual(list(self.base.iterdir()), [])


if __name__ == "__main__":
    unittest.main()
