a=list(map(int,input().split()))
c=[]
vt=[]
for i in range(len(a)):
  if a[i]%2!=0:
    c.append(a[i])
    vt.append(i)
c.sort()
for j in range(len(vt)):
  a[vt[j]]=c[j]
print(*a)