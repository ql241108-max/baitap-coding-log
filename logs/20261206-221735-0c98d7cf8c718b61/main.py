a=input().split()
b={}
kq=[]
for i in a:
  b[i]=b.get(i,0)+1
for i in range(len(b)):
  if b[i]==max(b.values()):
    kq.append(i)
print(min(kq))
