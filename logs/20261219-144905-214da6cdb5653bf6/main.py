a=list(map(int,input().split()))
b=list(map(int,input().split()))
kq=a.copy()
i,dt,j=0,0,0
if a[1]-a[0]>0 :
  ka="tang"
else:
  ka="giam"
if ka=="tang":
  while i<len(b) and b[i]<a[j]:
    j+=1
    if b[i]<a[j]:
      kq.insert(j+dt,b[i])
      i+=1
      dt+=1
print(kq+b[i:len(b)])
      
  
  