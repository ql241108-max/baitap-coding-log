a=list(map(int,input().split()))
b=list(map(int,input().split()))
kq=[]
for i in a:
  for j in b:
    if i==j:
      kq.append(i)
print(kq)