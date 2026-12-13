from glob import*
a=open(f:=glob('/input/*')[0]).read().split()[1:];o=''
while a:
 r=int(a[0])+2;w=int(a[1])+1;s='#'.join(a[2:r])+'#'*w;a=a[r:];d={s.find('S'):0};q=[*d]
 for p in q:
  for n in p-1,p+1,p-w,p+w:
   if'#'!=s[n]and n not in d:d[n]=d[p]+1;q+=n,
 o+=f"{d.get(s.find('E'),-1)}\n"
open('/output'+f[6:-2]+'out','w').write(o)