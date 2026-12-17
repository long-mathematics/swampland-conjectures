"""Compare the printed certificates with the program inputs."""
from pathlib import Path
import re
from sextic import D,full,budget,deg
from surfaces import short,long
s=Path("physical-tadpole.tex")
if not s.exists():s=Path("../papers/physical-tadpole.tex")
s=s.read_text()
for name,v in zip('*bd',[full,budget,deg]):
 t=s.split('G_'+name+'={}',1)[1].split(r'\end{align*}',1)[0]
 w=[]
 for sign,k,a,h in re.findall(r'([+-]?)([CT])_\{(\d+)\}\^\{(\d+)\}',t):
  w.append((-1 if sign=='-' else 1)*D.index((k,tuple(map(int,a)),tuple(map(int,h)))))
 assert sorted(w)==sorted(v)
for name,v in zip('IJ',[short,long]):
 t=s.split(name+'={}',1)[1].split(')',1)[0].replace(r'\hspace{1em}','')
 assert list(map(int,re.findall(r'\d+',t)))==v
print('Five displayed cycle lists agree with the verification programs')
