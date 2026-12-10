import os,sys
from bisect import*
def s(d):
 t=d.split();i=1;o=[]
 for _ in range(int(t[0])):
  n=int(t[i]);i+=1;v=[]
  for x in map(int,t[i:i+n]):
   j=bisect_left(v,x)
   if j==len(v):v.append(x)
   else:v[j]=x
  i+=n;o.append(str(len(v)))
 return'\n'.join(o)+'\n'
p=None
try:
 for f in os.listdir('/input'):
  if f.endswith('.in'):p='/input/'+f;break
except:pass
if p:
 os.makedirs('/output',exist_ok=True)
 open('/output/'+os.path.basename(p)[:-3]+'.out','w').write(s(open(p,'rb').read()))
else:sys.stdout.write(s(sys.stdin.buffer.read()))
