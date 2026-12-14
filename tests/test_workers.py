"""Concurrency tests using the published installer and live child processes."""
from concurrent.futures import ThreadPoolExecutor
import json
import subprocess
import sys
import time
import unittest
from test_recovery import Project


class Workers(Project):
    def setUp(self):
        self.root=self.base/self._testMethodName
        self.root.mkdir()

    def start(self,*flags):
        return self.cli("start","audit","Review","Findings",*flags)

    def reserve(self,*args):
        a=self.cli("take",*args)
        self.cli("claim",a["token"])
        return a

    def settle(self,a):
        return self.cli("finish",a["token"],"ok","checked","--evidence","report","--idle")

    def test_resize_and_dependencies(self):
        self.assertEqual(self.start()["workers"],1)
        self.cli("add","A20","depends","--after",1)
        self.cli("add","A20","separate")
        first=self.reserve()
        self.cli("take",reject=True)
        self.assertEqual(self.cli("workers",2)["ready_order"],3)
        self.cli("take","--order",2,reject=True)
        second=self.reserve()
        self.assertEqual(second["id"],3)
        self.cli("attach",first["token"],"worker-a")
        self.cli("attach",second["token"],"worker-a",reject=True)
        self.cli("final",reject=True)
        self.assertEqual(self.cli("workers",1)["occupied"],2)
        self.assertEqual(self.settle(first)["occupied"],1)
        self.cli("take",reject=True)
        self.settle(second)
        self.assertEqual(self.reserve()["id"],2)

    def test_writers(self):
        self.cli("start","code","Implement","Works","--first","A06","--workers",2)
        self.cli("add","A06","second")
        one=self.reserve("--owns","src/a")
        for path in ("src","SRC/A/sub","../outside",".local-ams"):
            self.cli("take","--owns",path,reject=True)
        self.cli("take",reject=True)
        two=self.reserve("--owns","src/b")
        self.settle(two)
        self.settle(one)

    def test_swarm(self):
        for mode in ("local","local-frontier"):
            self.start_rejected(mode)
        self.start("--mode","frontier","--swarm")
        for i in range(4):
            self.cli("add","A20",f"Review {i}")
        workers=[self.reserve() for i in range(5)]
        self.cli("take",reject=True)
        self.assertEqual(self.cli("status")["occupied"],5)
        self.assertFalse(self.cli("pause")["swarm"])
        self.cli("resume")
        for a in reversed(workers):
            self.settle(a)
        self.assertEqual(self.cli("status")["occupied"],0)

    def start_rejected(self,mode):
        self.cli("start","audit","Review","Report","--mode",mode,"--swarm",reject=True)

    def test_atomic_capacity(self):
        self.start("--workers",2)
        for i in range(3):
            self.cli("add","A20",str(i))
        def take(_):
            return subprocess.run([sys.executable,"-B",self.scripts/"ams.py","--root",self.root,"take"],
                                  capture_output=True,text=True,timeout=15)
        with ThreadPoolExecutor(5) as pool:
            results=list(pool.map(take,range(5)))
        tokens={json.loads(p.stdout)["token"] for p in results if p.returncode==0}
        self.assertEqual(len(tokens),2)
        self.assertEqual(self.cli("status")["occupied"],2)

    def test_two_live_processes(self):
        self.start("--workers",2)
        self.cli("add","A20","second")
        a,b=self.reserve(),self.reserve()
        children=[]
        try:
            for i,order in enumerate((a,b)):
                code=f"""from pathlib import Path
import time
Path('started{i}').touch()
end=time.monotonic()+15
while not Path('release{i}').exists() and time.monotonic()<end: time.sleep(.02)
"""
                children.append(subprocess.Popen([sys.executable,"-B",self.scripts/"workspace.py","--root",self.root,
                    "--work",order["work_id"],"--",sys.executable,"-B","-c",code],cwd=self.root))
            for _ in range(200):
                if all((self.root/f"started{i}").exists() for i in range(2)):
                    break
                time.sleep(.025)
            self.assertTrue(all((self.root/f"started{i}").exists() for i in range(2)))
            for order in (a,b):
                self.cli("recover",order["token"],"idle","--idle",reject=True)
            (self.root/"release0").touch()
            self.assertEqual(children[0].wait(timeout=5),0)
            self.assertEqual(self.settle(a)["active"]["token"],b["token"])
            self.cli("recover",b["token"],"idle","--idle",reject=True)
        finally:
            for i,c in enumerate(children):
                (self.root/f"release{i}").touch()
                c.wait(timeout=18)
        self.settle(b)

    def test_sibling_commands_and_recovery(self):
        self.start("--workers",2)
        self.cli("add","A20","second")
        a,b=self.reserve(),self.reserve()
        self.work=a["work_id"]
        args=("--",sys.executable,"-c","print(6)")
        self.runner("--test","sum",*args)
        self.work=b["work_id"]
        self.runner("--test","renamed",*args,reject=True)
        self.runner("--test","sum","--",sys.executable,"-c","print(7)",reject=True)
        self.cli("recover",b["token"],"inactive","--idle")
        self.assertEqual(self.cli("status")["active"]["token"],a["token"])
        self.work=a["work_id"]
        self.runner("--observe","sum","pass","--evidence","6")
        self.settle(a)
        self.assertEqual(self.reserve()["role"],"X01")

    def test_tracked(self):
        spec=dict(schema="agent-objective/v1",objective="Review",tags=["software"],constraints=[],
                  max_attempts=4,acceptance=[dict(id="a",criterion="works")])
        (self.root/"objective.json").write_text(json.dumps(spec))
        self.cli("init","objective.json","--workers",2)
        def write(*args):
            return self.cli("--revision",self.cli("status")["revision"],*args)
        for key in ("alpha","beta"):
            task=dict(id=key,action_kind="read",capabilities=[],depends_on=[],outputs=["report"],
                      procedure="references/workflows/creation.md",instruction="inspect",effect=None)
            (self.root/"task.json").write_text(json.dumps(task))
            write("add-task","task.json","--role","A20")
        orders=[write("take","--stage",key,"--authority","fixture") for key in ("alpha","beta")]
        for a in orders:
            self.cli("claim",a["token"])
            (self.root/a["artifact_dir"]/"report.txt").write_text("observed")
        for a in reversed(orders):
            self.cli("finish",a["token"],"ok","observed","--evidence","report","--idle","--proof","report=report.txt")
        self.assertEqual(self.cli("status")["occupied"],0)


if __name__=="__main__":
    unittest.main()
