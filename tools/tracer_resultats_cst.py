"""Trace les exports réels CST : S11 complexe et directivité angulaire.

Dependencies : numpy et matplotlib. Les valeurs de directivité ne sont pas un gain réalisé.
"""
from pathlib import Path
import argparse,json,os
parser=argparse.ArgumentParser()
parser.add_argument('--s11',type=Path,required=True)
parser.add_argument('--avant',type=Path)
parser.add_argument('--farfield',type=Path,required=True)
parser.add_argument('--sortie',type=Path,required=True)
args=parser.parse_args();args.sortie.mkdir(parents=True,exist_ok=True)
os.environ.setdefault('MPLCONFIGDIR',str(args.sortie/'.mplcache'))
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.colors import Normalize
from matplotlib.cm import ScalarMappable

def complex_rows(path):
    rows=[]
    for line in path.read_text().splitlines()[1:]:
        tokens=line.replace(',','.').split()
        if len(tokens)==3:rows.append([float(v) for v in tokens])
    a=np.asarray(rows)
    if len(a)<100:raise ValueError('Export S11 incomplet')
    return a[:,0]*1000,a[:,1]+1j*a[:,2]

f,s=complex_rows(args.s11);db=20*np.log10(np.maximum(abs(s),1e-15));k=int(np.argmin(abs(f-868)))
fig,ax=plt.subplots(figsize=(10,5.2),layout='constrained')
if args.avant:
    fa,sa=complex_rows(args.avant)
    ax.plot(fa,20*np.log10(np.maximum(abs(sa),1e-15)),color='#b45309',lw=1.5,label='Variante élargie avant accord')
ax.plot(f,db,color='#0369a1',lw=2,label=f'Géométrie réglée — {db[k]:.2f} dB à 868 MHz')
ax.axvline(868,color='#374151',ls=':',lw=1.2)
ax.axhline(-10,color='#6b7280',ls='--',lw=1,label='Repère −10 dB')
ax.scatter([f[k]],[db[k]],color='#0369a1',zorder=5)
ax.set(xlim=(max(750,min(f)),min(986,max(f))),ylim=(-40,1),xlabel='Fréquence (MHz)',ylabel='S11 (dB)',title='Accord à 868 MHz — simulation CST du modèle simplifié')
ax.grid(alpha=.22);ax.legend(loc='lower right',fontsize=9)
fig.savefig(args.sortie/'s11_868.png',dpi=180);plt.close(fig)

raw=args.farfield.read_text()
if 'Abs(Dir.)' not in raw.splitlines()[0]:raise ValueError('Le fichier ne décrit pas une directivité CST.')
rows=[]
for line in raw.splitlines()[2:]:
    fields=line.split()
    if len(fields)==8:
        try:rows.append([float(v) for v in fields])
        except ValueError:pass
a=np.asarray(rows);theta=np.unique(a[:,0]);phi=np.unique(a[:,1]);D=np.full((len(theta),len(phi)),np.nan)
for row in a:D[np.searchsorted(theta,row[0]),np.searchsorted(phi,row[1])]=row[2]
if not np.all(np.isfinite(D)):raise ValueError('Grille farfield incomplète')
peak=float(D.max());peak_index=np.unravel_index(np.argmax(D),D.shape)
dc=np.column_stack([D,D[:,0]]);phic=np.r_[phi,360]
th,ph=np.meshgrid(np.deg2rad(theta),np.deg2rad(phic),indexing='ij')
radius=10**((dc-peak)/10);x=radius*np.sin(th)*np.cos(ph);y=radius*np.sin(th)*np.sin(ph);z=radius*np.cos(th)
fig=plt.figure(figsize=(12,5.6),layout='constrained');ax=fig.add_subplot(121,projection='3d');norm=Normalize(vmin=max(-20,float(D.min())),vmax=peak)
ax.plot_surface(x,y,z,facecolors=plt.cm.viridis(norm(dc)),rstride=1,cstride=1,linewidth=0,antialiased=True,shade=False)
ax.set(xlim=(-1,1),ylim=(-1,1),zlim=(-1,1),xlabel='x',ylabel='y',zlabel='z',title='Rayonnement à 868 MHz\nRayon : directivité linéaire normalisée')
ax.set_box_aspect((1,1,1));fig.colorbar(ScalarMappable(norm=norm,cmap='viridis'),ax=ax,shrink=.6,pad=.03,label='Directivité (dBi)')
polar=fig.add_subplot(122,projection='polar')
for angle,color in [(0,'#0369a1'),(90,'#c2410c')]:
    p=int(np.argmin(abs(phi-angle)));op=int(np.argmin(abs(phi-(angle+180))))
    t=np.r_[theta,360-theta[-2:0:-1],360];cut=np.r_[D[:,p],D[-2:0:-1,op],D[0,p]]-peak
    polar.plot(np.deg2rad(t),np.clip(cut,-30,0)+30,color=color,label=f'Plan φ = {angle}°')
polar.set_theta_zero_location('N');polar.set_theta_direction(-1);polar.set_ylim(0,30);polar.set_yticks([0,10,20,30],['−30','−20','−10','0 dB']);polar.set_title('Coupes normalisées au maximum');polar.legend(loc='lower right',bbox_to_anchor=(1.2,-.15))
fig.suptitle(f'Directivité CST — maximum échantillonné : {peak:.2f} dBi',fontsize=12)
fig.savefig(args.sortie/'farfield_868.png',dpi=180);plt.close(fig)
impedance=50*(1+s[k])/(1-s[k]);imin=int(np.argmin(db))
report={'S11_868_dB':float(db[k]),'frequence_creux_MHz':float(f[imin]),'S11_creux_dB':float(db[imin]),'impedance_868_ohms':[float(impedance.real),float(impedance.imag)],'directivite_max_echantillonnee_dBi':peak,'direction_max_deg':{'theta':float(theta[peak_index[0]]),'phi':float(phi[peak_index[1]])},'reserve':'Modèle CST simplifié ; la directivité ne mesure pas le gain réalisé ni la portée de la carte assemblée.'}
(args.sortie/'mesures_radio.json').write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf-8')
print(json.dumps(report,ensure_ascii=False,indent=2))
