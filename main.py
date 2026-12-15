from glob import*
from bisect import*
for f in glob('/input/*'):
 r=''
 for s in[*open(f)][2::2]:
  d=[]
  for x in map(int,s.split()):
   j=bisect(d,x-1);d[j:j+1]=x,
  r+=f'{len(d)}\n'
 open('/output/%s.out'%f[7:-3],'w').write(r)