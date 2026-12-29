so=list(map(int,input().split()))
k=int(input())
kq=[]
s=[]
while len(so)>0:
  i=so.pop(0)
  a=k-i
  if a in so and (i,a) not in kq :
    kq.append((i,a))
    a.append(i)
for op in range(len(a)):
  for j in range(op+1,len(a)):
    if a[j]==min(a):
      a[i],a[j]=a[j],a[i]
print(kq)
    