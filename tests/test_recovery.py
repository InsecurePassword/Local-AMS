"""Exercise the released CLI offline using isolated work under this directory."""
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

HERE = Path(__file__).resolve().parent


class Project(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        tmp = tempfile.TemporaryDirectory(dir=HERE)
        cls.addClassCleanup(tmp.cleanup)
        cls.base = Path(tmp.name)
        subprocess.run([sys.executable,"-B",HERE.parent/"Install-Local-AMS-Integrated.py",
                        "--core-only","--config-root",cls.base],check=True,capture_output=True)
        cls.scripts = cls.base/"skills/local-ams/scripts"

    def setUp(self):
        self.root = self.base/self._testMethodName
        self.root.mkdir()
        self.cli("start","specialist","Check total","Expected 6","--first","A13")
        self.take("A13")

    def cli(self,*args,runner=False,reject=False):
        command = "workspace.py" if runner else "ams.py"
        r = subprocess.run([sys.executable,"-B",self.scripts/command,"--root",self.root,*map(str,args)],
                           cwd=self.root,text=True,capture_output=True,timeout=20)
        self.assertEqual(bool(r.returncode),reject,r.stderr or r.stdout)
        self.assertNotIn("Traceback",r.stderr)
        if reject or runner:
            return r.stderr
        if args[0] == "claim":
            return json.loads(r.stdout.splitlines()[-1])
        return json.loads(r.stdout)

    def take(self,role):
        order = self.cli("take")
        self.assertEqual(order["role"],role)
        self.work,self.token = order["work_id"],order["token"]
        return self.cli("claim",self.token)["assignment"]

    def runner(self,*args,**kw):
        return self.cli("--work",self.work,*args,runner=True,**kw)

    def finish(self,*flags,result="fail",reject=False):
        return self.cli("finish",self.token,result,"observation","--idle","--evidence","fixture report",
                        *flags,reject=reject)

    def attempt(self,fix=None,reject=False,label="sum"):
        args = ("--correction",fix) if fix else ()
        return self.runner("--test",label,*args,"--",sys.executable,"sum.py",reject=reject)


class Recovery(Project):
    def test_wrong_output_exit_zero_and_independent_review(self):
        for i in (1,2,3):
            (self.root/"sum.py").write_text(f"print({i})")
            self.attempt(f"Rev-{i}" if i>1 else None)
            self.runner("--observe","sum","bad","--evidence",f"Expected 6, got {i}")
            self.assertEqual(self.cli("status")["diagnosis"]["checks"]["sum"],"audit" if i==3 else "failed")
            self.assertEqual(self.cli("status")["queued"],0)
        self.attempt("fourth",reject=True)
        self.attempt("renamed",reject=True,label="alias")
        self.runner("--",sys.executable,"sum.py",reject=True)
        self.finish()
        self.cli("pause")
        self.cli("resume")
        self.cli("retry",1,"skip audit",reject=True)
        audit=self.take("A23")
        self.assertEqual(len(audit["failures"]),3)
        self.assertEqual(audit["corrections"],["Rev-2","Rev-3"])
        self.attempt("new data",reject=True)
        self.finish(result="ok",reject=True)
        self.finish("--audit","unknown",result="ok",reject=True)
        self.finish("--audit","test","--observation","fixture excluded two rows",result="ok")
        self.cli("retry",1,"correct fixture")
        self.take("A13")
        self.attempt(reject=True)
        (self.root/"sum.py").write_text("print(sum([1,2,3]))")
        self.attempt("restored omitted rows")
        self.runner("--observe","sum","pass","--evidence","6 observed")
        self.assertNotIn("diagnosis",self.finish(result="ok"))

    def test_unavailable_and_inconclusive_are_separate(self):
        for outcome in ("setup","missing","control","unknown"):
            self.runner("--test",outcome,"--",sys.executable,"-c",f"# {outcome}\nraise SystemExit(2)",reject=True)
            self.runner("--observe",outcome,outcome,"--evidence","no observed product failure")
        status=self.finish("--blocker","dependency",result="blocked")
        self.assertEqual(status["queued"],0)
        self.assertEqual(status["diagnosis"]["checks"],{})
        self.assertEqual(set(status["diagnosis"]["prerequisites"]),{"setup","missing","unknown"})
        self.cli("retry",1,"use existing environment")
        self.take("A13")
        self.finish("--blocker","dependency",result="blocked")
        self.cli("retry",1,"use existing environment",reject=True)
        self.cli("retry",1,"check supported build")
        self.take("A13")
        self.finish("--blocker","dependency",result="blocked")
        self.cli("retry",1,"same thing",reject=True)
        self.cli("retry",1,"verify restored tool","--new-input","restored","--observation","build now present")

    def test_missing_code_separate_from_bad_result(self):
        (self.root/"sum.py").write_text("print(5)")
        self.attempt()
        self.runner("--observe","sum","bad","--evidence","5 instead of 6")
        (self.root/"sum.py").unlink()
        self.attempt("fixture corrected",reject=True)
        self.runner("--observe","sum","missing","--evidence","sum.py is absent")
        self.attempt(reject=True)
        (self.root/"sum.py").write_text("print(7)")
        self.attempt("restore original program and change input")
        self.runner("--observe","sum","bad","--evidence","7 instead of 6")
        self.assertEqual(self.cli("status")["diagnosis"]["checks"],{"sum":"failed"})
        self.attempt("correction two")
        self.runner("--observe","sum","bad","--evidence","7 instead of 6")
        self.finish()
        self.assertEqual(len(self.take("A23")["failures"]),3)

    def test_no_start_cannot_be_a_behavior_failure(self):
        path = self.root/"absent-test-command"
        self.runner("--test","sum","--",path,reject=True)
        self.finish("--check","sum","bad",reject=True)
        self.runner("--test","sum","--",path,reject=True)
        self.runner("--test","sum","--correction","path corrected","--",path,reject=True)
        d = self.cli("status")["diagnosis"]
        self.assertFalse(d["checks"])
        launch, = d["launches"]
        self.assertEqual(d["launches"][launch],"probe")
        self.runner("--probe",launch)
        self.runner("--probe",launch,reject=True)
        self.runner("--test","sum","--correction","configuration corrected","--",path,reject=True)
        self.assertEqual(self.cli("status")["diagnosis"]["launches"][launch],"stopped")
        self.runner("--correction","unchanged","--",path,reject=True)
        self.assertEqual(self.finish(result="blocked")["queued"],0)

    def test_different_checks_recovery_and_pass_reset(self):
        for check in ("sum","other"):
            self.runner("--test",check,"--",sys.executable,"-c",f"print('{check}')")
            self.runner("--observe",check,"bad","--evidence","mismatch")
        self.runner("--test","sum","--correction","parser","--",sys.executable,"-c","print(6)")
        self.runner("--observe","sum","pass","--evidence","actual total 6")
        self.runner("--test","sum","--",sys.executable,"-c","print(5)")
        self.runner("--observe","sum","bad","--evidence","5")
        self.runner("--test","sum","--correction","input A","--",sys.executable,"-c","print(2)")
        self.runner("--observe","sum","bad","--evidence","2")
        self.runner("--test","sum","--correction","input B","--",sys.executable,"-c","print(4)")
        self.cli("recover",self.token,"inactive","--idle",reject=True)
        s=self.cli("recover",self.token,"inactive. log shows 4","--idle","--check","sum","bad")
        self.assertEqual(s["diagnosis"]["checks"],{"other":"failed","sum":"audit"})
        self.assertCountEqual([i["role"] for i in s["queue"]],["X01","A23"])


if __name__ == "__main__":
    unittest.main()
