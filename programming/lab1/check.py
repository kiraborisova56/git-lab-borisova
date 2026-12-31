from pathlib import Path
import subprocess
import sys

def run(data):
    return subprocess.run([sys.executable, str(Path(__file__).with_name('main.py'))], input=data, text=True, capture_output=True, timeout=5, check=True).stdout

out = run('1 5 6\n1 2 3\n1 1 2 3 3\n3\n')
for fragment in ['[2.0, 2.5, 3.0]', '[1, 4, 3, 1, 3]', '[3, 3, 2, 1, 1]']:
    assert fragment in out
assert '[2, 1, 1]' in run('5\n0\n1 1 2\n2\n')
assert '[2.0, 2.5, 3.0]' in run('1 5 6\n-2 1\n9 9 8\n2\n')
assert '[1, 1, 2]' in run('0\n0\n1 1 2\n4\n')
print('Проверка пройдена')
