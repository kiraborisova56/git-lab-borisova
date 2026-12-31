from pathlib import Path
import re

p = Path(__file__).parent
for ext in ['md','html']:
    for a,b in [('lab','week'),('week','lab')]:
        assert b+'.'+ext in (p/(a+'.'+ext)).read_text('utf8')
assert (p/'graph.png').is_file()
rows = re.findall(r'\| [А-Яа-я]+ \| (\d+) \| (\d+) \|',(p/'lab.md').read_text('utf8'))
assert sum(int(a) for a,b in rows) == 72
assert sum(int(b) for a,b in rows) == 120
print('Ссылки и итоги дневника проверены')
