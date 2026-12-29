a=list(map(int,input().split()))
k=int(input())
kq=0
for i in range(len(a)):
  if len(str(a[i]))==k:
    kq=kq+a[i]
print(kq)
    