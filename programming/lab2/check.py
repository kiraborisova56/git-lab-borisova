from pathlib import Path
import subprocess
import sys

def run(data):
    return subprocess.run([sys.executable, str(Path(__file__).with_name('main.py'))], input=data, text=True, capture_output=True, timeout=5, check=True).stdout

out = run('')
for fragment in ['-8.272785', '1.142206']:
    assert fragment in out
values = [float(row.split('=')[-1]) for row in out.splitlines()]
assert len(values)==5 and values[0]==values[1] and values[2]==values[3]==values[4]
from math import isclose
assert isclose(values[0], -8.272785231023895e-26, rel_tol=1e-12)
assert isclose(values[2], 1.1422067932698783e222, rel_tol=1e-12)
print('Проверка пройдена')
