a=list(map(int,input()))
for i in range(len(a)-1):
  for j in range(i,len(a)):
    if a[i]==min(a[i:]):
      continue
    elif a[j]==min(a[i:]) and a[i]!=min(a[i:]):
      a[i],a[j]=a[j],a[i]
      break 
print(*a)