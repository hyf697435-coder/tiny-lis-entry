from glob import*
from bisect import*
f=glob('/input/*.in')[0]
a=[*map(int,open(f).read().split())]
i=1;o=[]
while i<len(a):
 t=[]
 for x in a[i+1:i+a[i]+1]:
  j=bisect_left(t,x);t[j:j+1]=x,
 o+=str(len(t)),
 i+=a[i]+1
open(f.replace('input','output')[:-2]+'out','w').write('\n'.join(o))