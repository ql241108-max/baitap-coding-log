a=list(map(int,input().split()))
b=list(set(a))
l=[]
for i in range(1,len(b)):
  if b[i]-b[i-1]==1:
    for d in range(len(a)):
      if a[d]==b[i] or a[d]==b[i-1]:
        break 
    for c in range(len(a)-1,0,-1):
       if a[c]==b[i] or a[c]==b[i-1]:
         break 
    kq=a[d:c+1]
    kq1=kq.copy()
    for j in kq1:
      if j==b[i] or j==b[i-1]:
        continue 
      elif j>b[i] or j<b[i-1]:
        kq.remove(j)
    print(kq)
    l.append(len(kq))
print(max(l))
