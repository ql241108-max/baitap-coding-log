a=list(map(int,input().split()))
kq=[]
for i in range(1,len(a)-1):
  if a[i]>a[i-1] and a[i]>a[i+1]:
    kq.append(a[i])
print(sum(kq))
    