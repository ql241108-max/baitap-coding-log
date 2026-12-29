a=list(map(int,input().split()))
sl=[1]*len(a)
ss=[1]
kl
for i in range(len(a)-2,0,-1):
  for j in range(i+1,len(a)):
    if a[j]>=a[i]:
      dem=sl[i]+sl[j]
      ss.append(dem)
  sl[i]=max(ss)
print(sl)
