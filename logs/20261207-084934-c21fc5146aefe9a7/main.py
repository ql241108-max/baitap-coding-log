so=list(map(int,input().split()))
k=int(input())
kq=[]
for i in so:
  a=k-i
  if a in so :
    kq.append(tuple(k-1,i))
pint(kq)
    