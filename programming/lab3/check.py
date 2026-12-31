from pathlib import Path
import subprocess
import sys

def run(data):
    return subprocess.run([sys.executable, str(Path(__file__).with_name('main.py'))], input=data, text=True, capture_output=True, timeout=5, check=True).stdout

out = run('2\n4\n-3\n')
for fragment in ['среднее = 1.0', 'размах = 7.0']:
    assert fragment in out
assert 'размах = 0.0' in run('5\n\n5\n')
assert 'среднее =' not in run('')
out = run('-3\n-7\n1\n')
assert [float(s.split('=')[-1]) for s in out.splitlines() if '=' in s] == [-3,0,-5,4,-3,8]
print('Проверка пройдена')
