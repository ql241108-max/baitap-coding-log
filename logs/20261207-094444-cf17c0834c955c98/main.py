so=list(map(int,input().split()))
k=int(input())
kq=[]
xs=[]
while len(so)>0:
  a=k-so[0]
  b=so.pop(0)
  if a in so and (b,a) not in kq:
    kq.append((b,a))
    xs.append(b)
for i in range(len(xs)):
  for j in range(i+1,len(a)):
    if xs[j]==min(xs[i:len(xs)]):
      xs[i],xs[j]=xs[j],xs[i]
      kq[i],kq[j]=kq[j],kq[i]
      
print(kq)
  