ds=eval(input())
m=int(input())
kq=[]
for I in range(len(ds)):
  for j in range(len(ds)):
    b=sum(ds[I:j])%m
    kq.append(b)
print(max(kq))
    