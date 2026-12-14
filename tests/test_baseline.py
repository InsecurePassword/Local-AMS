"""Offline regressions against the installer. Run python -B -m unittest discover -s tests."""
from pathlib import Path
import subprocess
import sys
import time
import unittest

from test_recovery import Project


class Baseline(Project):
    def final(self, *flags):
        self.token = self.cli("final", *flags)["token"]
        return self.cli("claim", self.token)["assignment"]

    def test_suite_hold_and_repair_handoff(self):
        (self.root/"test_total.py").write_text("""import unittest
from pathlib import Path
class Total(unittest.TestCase):
    def test_amount(self):
        with Path("hits").open("a") as stream:
            stream.write("x")
        self.assertEqual(int(Path("amount").read_text()),6)
    def test_other(self):
        self.assertTrue(True)
""")
        run = ("--",sys.executable,"-B","-m","unittest")
        target = (*run,"test_total.Total.test_amount")
        suite = ("--test","everything",*run,"discover")
        for n in range(3):
            (self.root/"amount").write_text(str(n))
            fix = ("--correction",f"fix {n}") if n else ()
            self.runner("--test","sum","--log",f"attempt-{n}.txt",*fix,*target,reject=True)
            self.runner(*suite,reject=True)
            self.runner("--observe","sum","bad","--evidence",f"got {n}, expected six")
            self.runner(*suite,reject=True)
        self.assertEqual((self.root/"hits").read_text(),"xxx")
        self.runner("--test","other",*run,"test_total.Total.test_other")
        self.runner("--observe","other","pass","--evidence","sibling ran")
        self.finish()
        self.take("A23")
        self.finish("--audit","test","--observation","fixture missing rows",result="ok")
        self.cli("add","A13","Apply review","--replaces",1)
        notes = self.take("A13")["affected_checks"]["sum"]
        self.assertEqual(notes["observation"],"fixture missing rows")
        self.assertEqual(notes["verdict"],"test")
        self.assertEqual(notes["changes"],["fix 1","fix 2"])
        self.assertEqual(len(notes["failures"]),3)
        self.runner(*suite,reject=True)
        (self.root/"amount").write_text("6")
        self.runner("--test","sum","--correction","restored rows",*target)
        self.runner("--observe","sum","pass","--evidence","all rows present")
        self.assertEqual((self.root/"hits").read_text(),"xxxx")
        self.runner(*suite)
        self.runner("--observe","everything","pass","--evidence","both passed")
        self.finish(result="ok")
        self.cli("resolve",1,"corrected","--replacement",3)
        self.assertNotIn("affected_checks",self.final())

    def test_recovery_waits_for_exit_and_reconciliation(self):
        code = """from pathlib import Path
import time
Path('started').touch()
end = time.monotonic() + 15
while not Path('release').exists() and time.monotonic() < end:
    time.sleep(.025)
Path('done').touch()"""
        recover = ("recover",self.token,"host reports idle","--idle")
        with subprocess.Popen([sys.executable,"-B",self.scripts/"workspace.py","--root",self.root,
                               "--work",self.work,"--",sys.executable,"-B","-c",code],cwd=self.root) as worker:
            try:
                for _ in range(200):
                    if (self.root/"started").exists() or worker.poll() is not None:
                        break
                    time.sleep(.025)
                self.assertTrue((self.root/"started").exists())
                self.assertIn("live",self.cli(*recover,reject=True))
                self.assertEqual(self.cli("status")["active"]["token"],self.token)
            finally:
                (self.root/"release").touch()
                worker.wait(timeout=10)
        self.assertEqual(worker.returncode,0)
        self.assertTrue((self.root/"done").exists())
        self.cli(*recover)
        self.cli("retry",1,"before reconciliation",reject=True)
        self.cli("add","A13","Replace","--replaces",1,reject=True)
        self.take("X01")
        self.finish(result="ok")
        self.cli("retry",1,"verified effects")
        self.take("A13")

    def test_final_requires_changed_prerequisite(self):
        self.finish(result="ok")
        self.final()
        for i in (1,2):
            self.finish("--blocker","runtime",result="blocked")
            self.take("A03")
            self.assertEqual(self.finish(result="ok")["next"],"RECHECK_BLOCKER")
            self.cli("final",reject=True)
            self.cli("final","--new-input","fixture report","--observation","observation",reject=True)
            if i==2:
                self.cli("final","--new-input","runtime 1","--observation","probe 1",reject=True)
            self.cli("add","A13","Independent work")
            self.take("A13")
            self.finish(result="ok")
            self.cli("final",reject=True)
            self.assertNotIn("blocker",self.final("--new-input",f"runtime {i}","--observation",f"probe {i}"))
        self.assertEqual(self.finish(result="pass")["state"],"COMPLETE")

    def test_verified_baseline_cannot_excuse_a_new_failure(self):
        flags = ("--check","legacy","bad","--baseline","legacy","control report from original revision")
        self.finish(*flags,result="ok")
        self.cli("add","A13","Check current requirement")
        self.take("A13")
        self.finish("--check","sum","pass",result="ok")
        self.final()
        self.finish("--check","legacy","bad","--correction","check current candidate")
        self.take("A07")
        self.finish(result="ok")
        self.cli("final",reject=True)
        self.cli("add","A13","Recheck","--for-check","legacy")
        self.assertIn("legacy",self.take("A13")["affected_checks"])
        self.finish(*flags,"--correction","new comparison",result="ok",reject=True)
        self.finish("--check","legacy","pass","--correction","fixed issue",result="ok")
        self.final()
        self.finish(result="pass")

    def test_separate_baseline_allows_delivery(self):
        self.finish("--check","old","bad","--baseline","old","original build log",result="ok")
        self.cli("add","A13","Verify requested behavior")
        self.take("A13")
        self.finish("--check","sum","pass",result="ok")
        self.assertNotIn("affected_checks",self.final())
        status = self.finish("--check","sum","pass",result="pass")
        self.assertEqual(status["state"],"COMPLETE")
        self.assertEqual(status["diagnosis"]["baseline"],["old"])

    def test_independent_interpreters_and_shared_replacement_limit(self):
        missing = self.root/"missing"/Path(sys.executable).name
        self.runner("--",missing,"-V",reject=True)
        failed = self.cli("status")["diagnosis"]["launches"]
        self.runner("--",sys.executable,"-V")
        self.assertEqual(failed,self.cli("status")["diagnosis"]["launches"])
        self.finish("--blocker","runtime",result="blocked")
        self.cli("retry",1,"check project runtime")
        self.take("A13")
        self.finish(result="blocked")
        self.cli("add","A13","check fallback","--replaces",1)
        self.take("A13")
        self.finish(result="blocked")
        for order in (1,2):
            self.cli("retry",order,"fresh worker",reject=True)
            self.cli("add","A13","again","--replaces",order,reject=True)
        self.cli("retry",1,"probe repaired runtime","--new-input","runtime restored","--observation","version check")


class Scope(Project):
    def setUp(self):
        self.root = self.base/self._testMethodName
        self.root.mkdir()

    def test_no_private_writes(self):
        for phrase in ("No project writes of any kind","Do not write anything to disk.","Do not write any files anywhere."):
            result = self.cli("start","audit","Inspect","Report","--constraints",phrase)
            self.assertEqual(result["state"],"NO_WRITE")
            self.assertEqual(list(self.root.iterdir()),[])

    def test_inspection_only_and_repair(self):
        for flow in ("map","research","audit","verify"):
            self.root = self.base/flow
            self.root.mkdir()
            self.cli("start",flow,"Inspect","Report","--first","A06")
            order = self.cli("take")
            self.token = order["token"]
            self.assertEqual(self.cli("claim",self.token)["scope"],"inspect")
            self.finish("--changed","sample.py",result="ok",reject=True)
        for flow,role in (("audit","A22"),("verify","A11")):
            self.root = self.base/(flow+"-repair")
            self.root.mkdir()
            state = self.cli("start",flow,"Inspect and fix","Works","--repair")
            self.assertEqual(state["flow"],"maintain")
            self.cli("add","A06","Fix","--first")
            self.take(role)
            self.finish("--changed","sample.py",result="ok",reject=True)
            self.finish("--check","old","bad","--baseline","old","separate control",result="ok")
            self.take("A06")
            self.finish("--changed","sample.py","--covers","goal",result="ok")


if __name__ == "__main__":
    unittest.main()
