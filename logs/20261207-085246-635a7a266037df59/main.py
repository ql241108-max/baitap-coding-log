so=list(map(int,input().split()))
k=int(input())
kq=[]
for i in so:
  a=k-i
  if a in so and a!=i:
    kq.append((a,i))
print(kq)
    