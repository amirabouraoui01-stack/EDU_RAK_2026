"""Prépare la variante élargie ; ne lance pas de simulation et ne prétend pas l'accorder."""
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
PROJECT = ROOT / 'VeillePorte'
LIB = PROJECT / 'footprints/VeillePorte_Antennes.pretty'
NAME = 'veilleporte_868_36x20_1p6'

footprint = (ROOT / 'archives/reference_antenne_30x20/IFA_868_CST_30x20_PisteFine.kicad_mod').read_text(encoding='utf-8')
footprint = footprint.replace('IFA_868_CST_30x20_PisteFine', 'IFA_868_CST_36x20_PisteFine')
for old, new in [
    ('(xy 23.17 ', '(xy 28 '), ('(xy 22.17 ', '(xy 27 '),
    ('(xy -6 ', '(xy -7 '), ('(xy 24 ', '(xy 29 '),
    ('(start -6 ', '(start -7 '), ('(end 24 ', '(end 29 '),
    ('(start -6.25 ', '(start -7.25 '), ('(end 24.25 ', '(end 29.25 '),
]:
    footprint = footprint.replace(old, new)
footprint = footprint.replace('copie 2D du modele CST piste fine',
                              'variante elargie 36x20, accord 868 MHz a revalider')
(LIB / 'IFA_868_CST_36x20_PisteFine.kicad_mod').write_text(footprint, encoding='utf-8', newline='\n')

source = (ROOT / 'archives/reference_antenne_30x20/veilleporte_868_piste_basse.vba.txt').read_text(encoding='utf-8')
params = {'pcb_x': 40, 'pcb_h': 1.6, 'x_left': 5, 'x_feed': 9,
          'x_right': 36.5, 'x_end': 36.5, 'x_last': 5, 'cap_x': 15.3}
for name, value in params.items():
    source = re.sub(r'(StoreParameter "' + name + r'", ")[^"]+("+)',
                    lambda m: m[1] + str(value) + m[2], source)

def translate_brick(match):
    text = match[0]
    name = re.search(r'\.Name "([^"]+)"', text)[1]
    if name in ['PCB', 'GND_top', 'GND_bottom']:
        return text
    if name == 'GND_bridge':
        return text.replace('"14.5", "15.5"', '"19.5", "20.5"')
    def translate_x(m):
        values = []
        for value in m.groups():
            try:
                value = f'{float(value) + 3:g}'
            except ValueError:
                pass  # Named x parameters were translated above.
            values.append(value)
        return f'.Xrange "{values[0]}", "{values[1]}"'
    return re.sub(r'\.Xrange "([^"]+)", "([^"]+)"', translate_x, text)

source = re.sub(r'With Brick\n.*?End With', translate_brick, source, flags=re.S)
(PROJECT / 'cst' / (NAME + '.vba.txt')).write_text(source, encoding='utf-8', newline='\n')
macro = ['Option Explicit', 'Sub Main()', 'Dim s As String', 's = ""']
for line in source.splitlines():
    macro.append('s = s & "' + line.replace('"', '""') + '" & vbCrLf')
macro += ['AddToHistory "VeillePorte antenne elargie 36x20 - non accordee", s',
          'SaveAs "' + (PROJECT / 'cst' / (NAME + '.cst')).as_posix() + '", True', 'End Sub']
(PROJECT / 'cst' / (NAME + '.bas')).write_text('\n'.join(macro) + '\n', encoding='utf-8')
print('Géométrie 36 × 20 mm préparée ; aucune simulation S11 ou farfield lancée.')
