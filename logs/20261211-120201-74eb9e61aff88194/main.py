n,m=map(int,input().split())
a=list(map(int,input().split()))
dv=n-m+1
ss=[]
kq=[]
for i in range(len(a)-n+m):
  if min(a[i:i+n-m+1])==a[i+i]:
    ss.append(a[i+i])
    kq.append(a[i:i+n-m+1])
for i in range(len(ss)):
  if ss[i]==min(ss):
    print(*kq[i])
    break
    
    

  
  