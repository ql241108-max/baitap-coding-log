def xx(ds):
  kq={}
  c=[A,B,C,D]
  x=sorted(ds)
  for i in range(4):
    kq[ds[i]]=c[i]
  for j in x:
    print(kq[j])
ds=[]
for i in range(4):
  a=input()
  ds.append(a)
  xx(ds)
  