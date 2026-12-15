n,m=map(int,input().split())
a=list(map(int,input().split()))
dv=n-m
ss=[]
kq=[]
if dv==0:
  print(min(a))
else:
  for i in range(len(a)-dv):
    if min(a[i:i+n-m+1])==a[i+i]:
      ss.append(a[i+i])
      kq.append(a[i:i+n-m+1])
  for i in range(len(ss)):
    if ss[i]==min(ss):
      print(*kq[i])
      break
    
    

  
  