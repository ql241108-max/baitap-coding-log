a=input().split()
b={}
kq=[]
for i in a:
  b[i]=b.get(i,0)+1
ln=max(b.values())
for i in range(len(b)):
  if b[i]==ln:
    kq.append(i)
print(min(kq))
