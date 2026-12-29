n=int(input())
ds=list(map(int,input().split()))
kq=[]
for i in range(n):
  if ds[i]==7:
    kq.append(i)
    print(i,end=" ")
if kq==[]:
  print("Not found")
  