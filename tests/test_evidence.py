"""Exercise actual reservations, claims, and per-outcome evidence with a disposable ledger."""
import json
import sqlite3
import unittest

from test_recovery import Project

JOINT = ("--basis", "docs", "--basis", "totals")
BOTH = ("--covers", "totals", "--covers", "docs")
PIN = ("--covers", "goal", "--pin", "schema.csv")


class Evidence(Project):
    def setUp(self):
        self.root = self.base / self._testMethodName
        self.root.mkdir()
        self.schema = self.root / "schema.csv"
        self.schema.write_text("price,quantity")

    def end(self, *args, result="ok", reject=False):
        return self.cli("finish", self.token, result, "checked", "--idle", "--evidence", "CSV fixture",
                        *args, reject=reject)

    def seed(self):
        self.cli("start", "code", "Read field names", "Compute totals", "--first", "A13")
        self.cli("add", "A06", "Calculate", "--after", 1)
        self.take("A13")
        self.end(*PIN)

    def test_specific_receipt_and_revalidation(self):
        self.seed()
        self.schema.write_text("price,units")
        self.cli("add", "A12", "Unrelated test")
        self.take("A12")
        state = self.end("--covers", "goal")
        self.assertEqual(state["missing"], [])
        self.assertEqual(state["recheck"], [1])
        self.assertEqual(state["next"], "RECHECK_PREREQUISITE")
        self.cli("take", reject=True)
        self.cli("add", "A20", "Verify new columns", "--recheck", 1)
        self.assertEqual(self.take("A20")["repin"], ["schema.csv"])
        self.end("--covers", "goal", reject=True)
        self.end(*PIN)
        self.assertEqual(self.take("A06")["id"], 2)

    def test_claim_and_finish_recheck_actual_inputs(self):
        self.seed()
        self.token = self.cli("take")["token"]
        data = self.schema.read_text()
        self.schema.unlink()
        self.assertIn("stale", self.cli("claim", self.token, reject=True))
        self.assertFalse(self.cli("status")["active"]["claimed"])
        self.schema.write_text(data)
        self.cli("claim", self.token)
        self.schema.write_text("price,units")
        self.assertIn("stale", self.end(reject=True))
        self.end(result="blocked")
        self.cli("add", "A06", "Replacement", "--replaces", 2)
        self.cli("take", reject=True)

    def test_resolved_order_follows_replacement_proof(self):
        self.cli("start", "code", "Get schema", "Compute totals", "--first", "A13")
        self.cli("add", "A06", "Calculate", "--after", 1)
        self.take("A13")
        self.end(result="blocked")
        self.cli("add", "A13", "Inspect exported CSV", "--replaces", 1)
        self.take("A13")
        self.end(*PIN)
        self.cli("resolve", 1, "new export inspected", "--replacement", 3)
        self.schema.write_text("price,units")
        self.assertEqual(self.cli("status")["recheck"], [1])
        self.cli("take", reject=True)
        self.cli("add", "A13", "Inspect revised CSV", "--recheck", 1)
        self.cli("add", "A13", "Duplicate", "--recheck", 3, reject=True)
        self.take("A13")
        self.end(*PIN)
        self.assertEqual(self.take("A06")["id"], 2)

    def test_final_rechecks_joint_proof_before_claim(self):
        self.cli("start", "code", "Help and totals", "Compute totals", "--first", "A13",
                 "--criterion", "docs=explain", "--criterion", "totals=compute", *JOINT)
        self.take("A13")
        self.end(*BOTH, "--pin", "schema.csv")
        order = self.cli("final")
        self.schema.write_text("price,units")
        self.assertIn("acceptance evidence changed", self.cli("claim", order["token"], reject=True))
        self.assertEqual(self.cli("status")["missing"], ["docs", "totals"])

    def test_transitive_staleness_and_upgrade(self):
        self.seed()
        self.take("A06")
        self.end()
        self.cli("add", "A14", "Read sample", "--after", 2)
        # Simulate the previous state format. Evidence must survive migration from receipts.
        with sqlite3.connect(self.root / ".local-ams/ams.sqlite") as db:
            state = json.loads(db.execute("SELECT body FROM state").fetchone()[0])
            del state["_prereqs"], state["proofs"]["goal"]["order"]
            db.execute("UPDATE state SET body=?", (json.dumps(state),))
        self.schema.write_text("price,units")
        self.cli("take", reject=True)
        self.cli("add", "A13", "Verify columns", "--recheck", 1)
        self.take("A13")
        self.assertEqual(self.end(*PIN)["recheck"], [2])
        self.cli("take", reject=True)
        self.cli("add", "A06", "Check calculations", "--recheck", 2)
        self.take("A06")
        self.end()
        self.take("A14")

    def test_planning_and_joint_scope(self):
        self.cli("start", "code", "Document totals", "Correct totals", "--first", "A04",
                 "--criterion", "docs=explain", "--criterion", "totals=compute", "--basis", "docs")
        self.take("A04")
        self.end("--covers", "docs", reject=True)
        self.end("--covers", "totals", reject=True)
        self.end()
        self.cli("add", "A35", "Help", "--basis", "docs")
        self.take("A35")
        self.end(*BOTH, reject=True)
        self.assertEqual(self.end("--covers", "docs")["missing"], ["totals"])
        self.cli("add", "A14", "Joint check", *JOINT)
        self.assertEqual(self.take("A14")["bases"], ["docs", "totals"])
        self.assertFalse(self.end(*BOTH)["missing"])

    def write(self, *args, reject=False):
        return self.cli("--revision", self.cli("status")["revision"], *args, reject=reject)

    def init(self):
        objective = dict(schema="agent-objective/v1", objective="Compute totals", tags=["software"],
                         constraints=[], max_attempts=3,
                         acceptance=[dict(id=k, criterion=k) for k in ("docs", "totals")])
        (self.root / "objective.json").write_text(json.dumps(objective))
        self.cli("init", "objective.json")

    def stage(self, key, role, *scope):
        spec = dict(id=key, action_kind="read", capabilities=[], depends_on=[], outputs=["report"],
                    procedure="references/workflows/creation.md", instruction="Check fixture", effect=None)
        (self.root / "task.json").write_text(json.dumps(spec))
        self.write("add-task", "task.json", "--role", role, *scope)
        order = self.write("take", "--stage", key, "--authority", "fixture")
        self.token = order["token"]
        self.cli("claim", self.token)
        (self.root / order["artifact_dir"] / "report.txt").write_text("CSV fixture")
        return ("--proof", "report=report.txt")

    def test_stage_scope_and_joint_check(self):
        self.init()
        proof = self.stage("plan", "A04", "--basis", "docs")
        self.end(*proof, "--covers", "docs", reject=True)
        self.end(*proof)
        proof = self.stage("manual", "A35", "--basis", "docs")
        self.end(*proof, "--covers", "totals", reject=True)
        self.end(*proof)
        proof = self.stage("verify-both", "A14", *JOINT)
        self.assertFalse(self.end(*proof, *BOTH)["missing"])

    def test_changed_stage_input_holds_claim_and_permits_recovery(self):
        self.init()
        intake = self.write("take", "--stage", "intake", "--authority", "fixture")
        self.token = intake["token"]
        self.cli("claim", self.token)
        brief = self.root / intake["artifact_dir"] / "brief.txt"
        brief.write_text("first")
        self.end("--proof", "brief=brief.txt")
        audit = self.write("take", "--stage", "capability-audit", "--authority", "fixture")
        brief.write_text("modified")
        self.assertIn("dependency", self.cli("claim", audit["token"], reject=True))
        self.assertFalse(self.cli("status")["active"]["claimed"])
        (self.root / audit["artifact_dir"] / "note.txt").write_text("cancelled before start")
        self.cli("recover", audit["token"], "inactive", "--proof", "diagnostic=note.txt", "--idle")
        self.write("retry", audit["id"], "reviewed interruption")
        self.write("take", "--stage", "capability-audit", "--authority", "fixture", reject=True)
        self.assertEqual(self.cli("status")["stale"], ["intake"])


if __name__ == "__main__":
    unittest.main()
