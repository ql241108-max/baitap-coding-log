so=list(map(int,input().split()))
k=int(input())
kq=[]
while len(so)>0:
  a=k-so[0]
  b=so.pop(0)
  if a in so and (b,a) not in kq:
    kq.append((b,a))
print(kq[0])
  