so=list(map(int,input().split()))
k=int(input())
kq=[]
for i in so:
  if k-i in so and i,k-i not in kq:
    kq.append(tuple(k-1,i))
pint(kq)
    