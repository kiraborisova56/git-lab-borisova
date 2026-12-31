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
print('Проверка пройдена')
