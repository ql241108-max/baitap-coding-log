so=list(map(int,input().split()))
k=int(input())
kq=[]
for i in so:
  a=k-i
  if a>i:
    a,i=i,a
  if a in so and a!=i and (a,i) not in kq:
    
      
    kq.append((a,i))
print(kq)
    