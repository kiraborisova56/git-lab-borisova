from pathlib import Path
from zipfile import ZipFile
from xml.etree import ElementTree as ET

with ZipFile(Path(__file__).with_name('lab7.xlsx')) as z:
    tables = []
    for i in range(1, 6):
        sheet = ET.fromstring(z.read(f'xl/worksheets/sheet{i}.xml'))
        cells = sheet.findall('.//{*}c')
        assert all(c.get('t') != 'e' for c in cells)
        tables.append({c.get('r'): c.findtext('{*}v') for c in cells})
a = tables[1]
assert float(a['I7']) == min(float(a[col+'7']) for col in 'DEFGH') == 25
b = tables[2]
assert abs(float(b['G3']) - 10*float(b['T3'])) < 1e-10
print('Проверены пять листов, выпуск изделий и шаги таблиц')

c = tables[4]
assert float(c['C11']) == -3008
v = [float(c['I'+str(i)]) for i in range(14,18)]
for row in '5678':
    assert abs(sum(float(c[col+row])*t for col,t in zip('CDEF',v))-float(c['G'+row])) < 1e-9
print('Решение проверено подстановкой')

from math import cos, sin, isclose
for row in range(5, 26):
    x = float(b['B'+str(row)])
    y = float(b['C'+str(row)])
    assert isclose(y, 5*(1+cos(x))*sin(10*x), abs_tol=1e-7)
print('Значения функции проверены на первой сетке')
