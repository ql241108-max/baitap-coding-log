a=input().split()
b={}
kq=[]
for i in a:
  b[i]=b.get(i,0)+1
ln=max(b.values())
for i,c in c.items():
  if c==ln:
    kq.append(i)
print(min(kq))
