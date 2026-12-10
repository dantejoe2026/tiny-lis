from os import listdir
from bisect import*
f=listdir('/input')[0];v=map(int,open('/input/'+f).read().split());w=open('/output/'+f[:-2]+'out','w')
for _ in range(next(v)):
 d=[]
 for x in[next(v)for _ in range(next(v))]:d[(j:=bisect_left(d,x)):j+1]=[x]
 print(len(d),file=w)
