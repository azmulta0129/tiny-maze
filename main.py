from glob import*
f=glob('/input/*')[0];l=open(f).read().split();o=[];i=1
while i<len(l):
 r,c=map(int,l[i:i+2]);g='\n'.join(l[i+2:i+r+2]);i+=r+2;w=c+1;d={g.find('S'):0};q=[*d]
 for x in q:
  for y in x-1,x+1,x-w,x+w:
   if 0<=y<len(g)and g[y]not in'#\n'and y not in d:d[y]=d[x]+1;q+=y,
 o+=d.get(g.find('E'),-1),
open('/output/'+f[7:-3]+'.out','w').write('\n'.join(map(str,o)))