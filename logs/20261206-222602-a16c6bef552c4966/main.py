a=list(map(int,input().split()))
b={}
kq=[]
for i in a:
  b[i]=b.get(i,0)+1
ln=max(b.values())
for i,c in b.items():
  if c==ln:
    kq.append(i)
print(min(kq))
