so=list(map(int,input().split()))
k=int(input())
kq=[]
s=[]
while len(so)>0:
  i=so.pop(0)
  a=k-i
  if a in so and (i,a) not in kq :
    kq.append((i,a))
    s.append(i)
for op in range(len(a)):
  for j in range(op+1,len(a)):
    if s[j]==min(a):
      s[op],s[j]=s[j],s[op]
      kq[op],kq[j]=kq[j],kq[op]
print(kq)
    