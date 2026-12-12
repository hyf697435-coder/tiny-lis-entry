from glob import*
from bisect import*
import os
d=os.getenv('MAKEFUN_INPUT_DIR','/input')
f,=glob(d+'/*.in')
a=[*map(int,open(f).read().split())][1:];o=[]
while a:
 t=[]
 for x in a[1:a[0]+1]:
  j=bisect_left(t,x);t[j:j+1]=x,
 o+=str(len(t)),
 del a[:a[0]+1]
open(os.getenv('MAKEFUN_OUTPUT_DIR','/output')+'/'+f[len(d)+1:-2]+'out','w').write('\n'.join(o))