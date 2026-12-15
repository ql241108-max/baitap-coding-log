a=list(map(int,input().split()))
b=[]
c=map(int,input().split())
b.append(c)
kq=[]
for i in a:
  for j in b:
    if i==j and i not in kq:
      kq.append(i)
print(kq)