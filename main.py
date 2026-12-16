import os
f=os.listdir('/input')[0];t=open('/output/'+f[:-2]+'out','w')
a=open('/input/'+f).read().split();i=1
while i<len(a):
 r,c=map(int,a[i:i+2]);w=c+2
 g='#'* -~w+'##'.join(a[i+2:(i:=i+r+2)])+'#'* -~w
 e,s=map(g.index,'ES');q=v={s};d=0
 while q and e not in q:
  q={x+y for x in q for y in(1,-1,w,-w)if g[x+y]!='#'}-v;v|=q;d+=1
 print(d*(e in q)or-1,file=t)