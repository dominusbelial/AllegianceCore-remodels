"""Run from the batch root, optionally specifying model stems."""
from pathlib import Path
import subprocess as sp
import sys, tempfile, json, re

work = Path("work")
sculta = Path.home()/".local/bin/sculta"
families = {"mis01":["mis01","mis03","mis06"], "mis05":["mis05","mis07","mis08","mis09","mis10","mis11","mis15"], "mis13":["mis13","mis14"], "mis02":["mis02"], "mis12":["mis12"], "artifact":["artifact"]}
models = {name:rep for rep,group in families.items() for name in group}

def source(name):
    rep = models[name]
    body = (work/f"{rep}.sculta").read_text()
    # Activate the named palette. No substitution in geometry.
    return re.sub(rf"(?<!def ){rep}\(", f"{name}(", body)

def build(name,folder):
    path = folder/f"{name}.sculta"
    path.write_text(source(name))
    target = work/f"{name}.glb"
    args = [sculta,"eval","--strict","--scene","--out"]
    sp.run([*args,target,"--render",work/f"renders/{name}.png","--view","iso","--size","1400",path],check=True,stdout=sp.DEVNULL)
    copy = folder/target.name
    sp.run([*args,copy,path],check=True,stdout=sp.DEVNULL)
    assert target.read_bytes()==copy.read_bytes(), name
    lint = sp.run([sculta,"lint",path],capture_output=True,text=True)
    log = lint.stdout+lint.stderr
    (work/f"lint_{name}.txt").write_text(log)
    other = [l for l in log.splitlines() if ('WARN' in l or 'ERR:' in l) and 'PART_INTERSECTION' not in l]
    if other or 'ERR:' in log: print(other or log)
    command = next(l for l in Path("BRIEF.md").read_text().splitlines() if l.startswith("/snap/") and f"work/{name}.glb " in l)
    (work/f"check_{name}.json").unlink(missing_ok=True)
    with (work/f"check_{name}.txt").open("w") as out:
        sp.run(command.split(),stdout=out,stderr=sp.STDOUT,check=True)
    report = json.loads((work/f"check_{name}.json").read_text())
    print(name, report["fail"],"FAIL",report["warn"],"WARN",log.count("PART_INTERSECTION"),"part contacts")
    for r in report["results"]:
        if r["status"]!="PASS" or r["id"].startswith(("C4","E2")): print(r["id"],r["message"])
    return not (other or lint.returncode and 'PART_INTERSECTION' not in log or report['fail'])

if __name__=="__main__":
    with tempfile.TemporaryDirectory(dir='/tmp') as tmp:
        sys.exit(not all([build(name,Path(tmp)) for name in sys.argv[1:] or models]))
