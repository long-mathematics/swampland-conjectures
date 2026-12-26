"""Reproduce the new mathematical checks from any working directory.
Run with --full to include the symbolic F07 check and the full F06 searches.
"""
from argparse import ArgumentParser
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from subprocess import run
from tempfile import TemporaryDirectory
import os
import sys

here = Path(__file__).resolve().parent
root = here.parent
sys.path.insert(0,str(root))
from verify_tadpole import lifts

if not __debug__ or os.environ.get("PYTHONOPTIMIZE"):
    raise RuntimeError("Run without optimization to keep assertions enabled.")
env = dict(os.environ, PYTHONPATH=str(root))


def check(script,*args):
    print('Checking',script,flush=True)
    run([sys.executable,str(script),*args],check=True,env=env,cwd=here)


def all_six():
    with TemporaryDirectory() as tmp:
        exe = str(Path(tmp)/"six")
        run(["g++","-O3","-std=c++17",str(here/'six.cpp'),"-o",exe],check=True)
        out = run([exe],check=True,capture_output=True,text=True)
        print(out.stderr,flush=True)
        assert out.stdout == (here/'six.txt').read_text()
    check('verify_pass.py')


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('--full',action='store_true')
    args = parser.parse_args()
    # A unit weight, trivial phase group and charge cap two give the four
    # axis units and the four corners. A rounded disk omits the corners.
    assert {v[0] for _,v in lifts(((0,),),(1,),2)} == {
        (x,y) for x in range(-1,2) for y in range(-1,2) if x or y}
    print('Closed disk regression passed.')
    check('audit_f03.py')
    check('check_flux.py',root/'papers/fermat-curve.tex')
    for script in ['check_heisenberg.py','check_g21_independent.py','referee_g21.py',
                   'check_wall.py','referee_w17.py','audit_six.py','six_ranks.py']:
        check(script)
    if args.full:
        check('referee_f07.py',root/'papers/fermat-curve.tex',root/'papers/physical-tadpole.tex')
        with ThreadPoolExecutor(max_workers=3) as pool:
            jobs = [pool.submit(all_six),pool.submit(check,root/'verify_tadpole.py'),
                    pool.submit(check,root/'verify_five.py')]
            for job in jobs:
                job.result()
        check('charge_floor.py')
        check('sharp_six.py')
    print('All requested checks passed.',flush=True)


if __name__=='__main__':
    main()
