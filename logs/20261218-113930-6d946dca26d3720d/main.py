a=list(map(int,input()))
b=0
kq=0
for i in range(len(a)-1):
  if a[i]==min(a[i:]):
    continue 
  for j in range(len(a)-1,i+1,-1):
    if a[j]==min(a[i:]) and a[i]!=min(a[i:]):
      a[i],a[j]=a[j],a[i]
      b=1
      break 
  if b==1:
    break 
for i in range(len(a)):
  kq=kq*10+a[i]
print(kq)
