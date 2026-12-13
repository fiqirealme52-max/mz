import glob;f,=glob.glob('/input/*');a=[*open(f)][1:];o=open('/out'+f[3:-2]+'out','w')
while a:
 R,C=map(int,a[0].split());g=''.join(a[1:R+1])+'#'*C;a=a[-~R:];q=v={g.find('S')};e=g.find('E');d=0
 while q and e not in q:q={x+t for x in q for t in(1,-1,-~C,~C)if g[x+t]>'#'}-v;v|=q;d+=1
 print((-1,d)[e in q],file=o)
