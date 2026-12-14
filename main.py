import os
T,=os.listdir('/input')
n=open('/input/'+T).read().split()
t=open('/output/'+T[:-2]+'out','w')
for d in range(int(n.pop(0))):
  c,h=int(n.pop(0)),int(n.pop(0))+1;s='#'*h+'#'.join(n.pop(0)for d in range(c))+'#'*h;e=r={s.find('S')};p=0
  while s.find('E')not in r and r:r={v+a for v in r for a in(1,-1,-h,h)if s[v+a]>'#'}-e;p+=1;e|=r
  print(r and p or-1,file=t)