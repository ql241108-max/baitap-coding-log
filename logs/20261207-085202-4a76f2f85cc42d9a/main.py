so=list(map(int,input().split()))
k=int(input())
kq=[]
for i in so:
  if k-i in so :
    kq.append((a,i))
print(kq)
    