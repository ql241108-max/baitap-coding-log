a=list(map(int,input().split()))
b=list(map(int,input().split()))
kq=a.copy()
i,dt,j=0,0,0
if a[1]-a[0]>0 :
  ka="tang"
else:
  ka="giam"
if ka=="tang":
  while i<len(a) and j<len(b):
    if b[j]<a[i]:
      kq.insert(i+dt,b[j])
      dt+=1
      j+=1
    else:
      i+=1
  print(*kq+b[j:len(b)])
else:
  while i<len(a) and j<len(b):
    if b[j]>a[i]:
      kq.insert(i+dt,b[j])
      dt+=1
      j+=1
    else:
      i+=1
  print(*kq+b[j:len(b)])
    
  
  