import os;c,=os.listdir('/input');r=open('/input/'+c).read().split()[1:]
while r:
 h=int(r[1])+1;b=int(r[0]);s='#'*h+'#'.join(r[2:2+b])+'#'*h;r=r[2+b:];p=[s.find('S')];e={p[0]:0}
 for i in p:
  for a in i-h,i+h,i-1,i+1:
   if s[a]>'#'and a not in e:p+=[a];e[a]=e[i]+1
 print(e.get(s.find('E'),-1),file=open('/output/'+c[:-2]+'out','a'))