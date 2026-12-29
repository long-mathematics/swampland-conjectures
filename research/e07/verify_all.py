"""Run all E07 checks in dependency order, using the active interpreter."""
import subprocess
import sys
from pathlib import Path

programs = (
    'verify', 'links', 'rank3', 'spheres', 'deficit',
    'lower', 'angle_check', 'pairing', 'direct', 'sections',
    'frame_change', 'propagate', 'refine', 'chambers', 'totals',
    'develop', 'spectator',
)

if __name__=='__main__':
    for name in programs:
        print('Checking',name,flush=True)
        subprocess.run([sys.executable, '-E', str(Path(__file__).with_name(name+'.py'))],
                       check=True)
    print('E07 passed',len(programs),'programs')
