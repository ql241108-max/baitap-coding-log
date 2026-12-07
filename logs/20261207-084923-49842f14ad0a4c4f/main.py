so=list(map(int,input().split()))
k=int(input())
kq=[]
for i in so:
  a=k-i
  if a in so and i,k-i not in kq:
    kq.append(tuple(k-1,i))
pint(kq)
    