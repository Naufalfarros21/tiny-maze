import os;c,=os.listdir('/input');r=open('/input/'+c).read().split()[1:]
while r:
 b,h=int(r.pop(0)),int(r.pop(0))+1;s='#'.join(r[:b])+'#'*h;r=r[b:];p=[s.find('E')];e={p[0]:0}
 for i in p:
  for a in i-h,i+h,i-1,i+1:
   if s[a]>'#'and a not in e:p+=[a];e[a]=e[i]+1
 print(e.get(s.find('S'),-1),file=open('/output/'+c[:-2]+'out','a'))