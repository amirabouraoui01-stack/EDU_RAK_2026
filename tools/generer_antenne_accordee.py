"""Génère l'empreinte depuis le VBA CST après contrôle du S11 exporté.

Le contrôle porte sur le modèle simulé, pas sur le fonctionnement d'une carte assemblée.
"""
from pathlib import Path
import argparse, ast, re, math, json

parser=argparse.ArgumentParser()
parser.add_argument('--source',type=Path,required=True)
parser.add_argument('--s11',type=Path,required=True)
args=parser.parse_args()
root=Path(__file__).resolve().parents[1]
source=args.source.read_text(encoding='utf-8')
params={k:float(v) for k,v in re.findall(r'StoreParameter "([^"]+)", "([^"]+)"',source)}
rows=[]
for line in args.s11.read_text().splitlines()[1:]:
    values=line.replace(',','.').split()
    if len(values)==3:
        frequency,real,imag=map(float,values)
        rows.append((frequency,20*math.log10(max(math.hypot(real,imag),1e-15))))
if len(rows)<100:raise SystemExit('Export S11 incomplet.')
at868=min(rows,key=lambda row:abs(row[0]-.868))
near=min((row for row in rows if .838<=row[0]<=.898),key=lambda row:row[1])
if at868[1]>-10 or abs(near[0]-.868)>.002:
    raise SystemExit(f'Accord insuffisant : S11(868)={at868[1]:.2f} dB ; creux={near[0]*1000:.2f} MHz.')
if params.get('x_feed')!=9 or params.get('x_left')!=5:
    raise SystemExit('Les contacts RF/GND ont bougé : un nouveau raccordement PCB serait nécessaire.')

def calc(expression):
    def visit(node):
        if isinstance(node,ast.Expression):return visit(node.body)
        if isinstance(node,ast.Constant) and isinstance(node.value,(int,float)):return node.value
        if isinstance(node,ast.Name):return params[node.id]
        if isinstance(node,ast.UnaryOp) and isinstance(node.op,ast.USub):return -visit(node.operand)
        if isinstance(node,ast.BinOp):
            a,b=visit(node.left),visit(node.right)
            if isinstance(node.op,ast.Add):return a+b
            if isinstance(node.op,ast.Sub):return a-b
            if isinstance(node.op,ast.Mult):return a*b
            if isinstance(node.op,ast.Div):return a/b
        raise ValueError(expression)
    return visit(ast.parse(expression,mode='eval'))

rects=[];polygons=[]
for block in re.findall(r'With Brick\n(.*?)End With',source,re.S):
    name=re.search(r'\.Name "([^"]+)"',block)[1]
    if name in ['PCB','GND_top','GND_bottom','GND_bridge']:continue
    x1,x2=[calc(v) for v in re.search(r'\.Xrange "([^"]+)", "([^"]+)"',block).groups()]
    y1,y2=[calc(v) for v in re.search(r'\.Yrange "([^"]+)", "([^"]+)"',block).groups()]
    assert x1<x2 and y1<y2
    rects.append([name,x1,x2,y1,y2])
    pts=[(x1-9,40.51-y1),(x2-9,40.51-y1),(x2-9,40.51-y2),(x1-9,40.51-y2)]
    polygons.append('(gr_poly (pts '+' '.join(f'(xy {x:.6f} {y:.6f})' for x,y in pts)+') (width 0) (fill yes))')
assert len(rects)==13
lib=root/'VeillePorte/footprints/VeillePorte_Antennes.pretty'
template_path=lib/'IFA_868_CST_36x20_PisteFine.kicad_mod'
if not template_path.exists():
    template_path=root/'archives/antenne_36x20_avant_accord/IFA_868_CST_36x20_PisteFine.kicad_mod'
template=template_path.read_text(encoding='utf-8')
start=template.index('(primitives');depth=0;end=None
for i in range(start,len(template)):
    if template[i]=='(':depth+=1
    elif template[i]==')':
        depth-=1
        if depth==0:end=i+1;break
assert end
name='IFA_868_CST_36x20_Accord868'
output=(template[:start]+'(primitives '+' '.join(polygons)+')'+template[end:]).replace('IFA_868_CST_36x20_PisteFine',name)
output=output.replace('variante elargie 36x20, accord 868 MHz a revalider','geometrie accordee dans CST simplifie ; PCB reel a valider')
(lib/(name+'.kicad_mod')).write_text(output,encoding='utf-8',newline='\n')
report={'empreinte':'VeillePorte_Antennes:'+name,'source_cst':args.source.name,'source_s11':args.s11.name,'parametres_CST':params,'S11_868_dB':at868[1],'frequence_creux_MHz':near[0]*1000,'S11_creux_dB':near[1],'rectangles_CST':rects,'reserve':'Accord du modele CST simplifie uniquement ; empilage reel, boitier et prototype a valider.'}
(root/'docs/accord_antenne_868.json').write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf-8')
print(json.dumps({k:v for k,v in report.items() if k not in ['rectangles_CST','parametres_CST']},ensure_ascii=False,indent=2))
