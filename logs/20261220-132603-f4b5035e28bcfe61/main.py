a=list(map(int,input().split()))
b=a[::-1]
sl={}
for i in range(len(a)-2,0,-1):
  dem=0
  for j in range(i,len(a)):
    if a[j]>=a[i]:
      dem+=1
print(b)
