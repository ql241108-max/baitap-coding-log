n=int(input())
ds=list(map(int,input().split()))
kq=[]
for i in range(n):
  if ds[i]==7:
    kq.append(i)
if kq==[]:
  print("Not found")
else:
  print(*kq[::-1])
  