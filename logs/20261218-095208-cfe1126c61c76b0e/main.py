a=list(map(int,input().split()))
k=int(input())
sok=[]
kq=[]
for i in range(len(a)):
  if len(str(a[i]))==k:
    sok.append(i)
    kq.append(a[i])
kq.sort()
for i in range(len(sok)):
  a[sok[i]]=kq[i]
print(*a)
    