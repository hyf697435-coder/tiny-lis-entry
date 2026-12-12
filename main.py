from bisect import*
from glob import*
f,=glob('/input/*')
a=map(int,open(f).read().split());next(a);o=''
for n in a:
 t=[]
 for _ in range(n):
  j=bisect_left(t,x:=next(a));t[j:j+1]=x,
 o+=f'{len(t)}\n'
open('/output/'+f[7:-2]+'out','w').write(o)