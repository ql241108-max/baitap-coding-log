a=list(map(int,input().split()))
for i in range(len(a)):
  for j in range(i+1,len(a)):
    if a[j]%10==a[i]%10:
      if a[j]<a[i]:
        a[j],a[i]=a[i],a[j]
    elif a[j]%10<a[j]%10:
      a[j],a[i]=a[i],a[j]
print(*a)