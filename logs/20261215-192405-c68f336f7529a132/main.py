def sl(ds):
  kt={}
  for i in ds:
    if i not in kt:
      kt[i]=1
    else:
      kt[i]+=1
  for j in ds:
    if kt[j]==max(kt.values()):
      return f"{j} xuat hien nhieu nhat, som nhat, {kt[j]} lan"
ds=list(map(int,input().split()))
print(sl(ds))