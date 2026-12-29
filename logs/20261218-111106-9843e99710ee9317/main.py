a=list(map(int,input().split()))
b=list(set(a))
l=[]
for i in range(1,len(b)):
  if b[i]-b[i-1]==1:
    for d in a:
      if d==b[i] or d==b[i-1]:
        break 
    for c in a[::-1]:
       if c==b[i] or d==b[i-1]:
         break 
    kq=a[d:c+1]
    for j in kq:
      if j>b[i] or j<b[i-1]:
        kq.remove(j)
    print(kq)
    l.append(len(kq))
print(max(l))
