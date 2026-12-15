so=list(map(int,input().split()))
k=int(input())
kq=[]
while len(so)>0:
  i=so.pop(0)
  a=k-i
  if a in so:
    kq.append((i,a))
print(kq)
    