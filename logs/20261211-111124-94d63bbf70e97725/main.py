n,m=map(int,input().split())
a=list(map(int,input().split()))
dv=n-m+1
for i in range(len(a)-n+m):
  if min(a[i:i+n-m+1])==a[i+i]:
    print(*a[i:i+n-m+1])
    break
    

  
  