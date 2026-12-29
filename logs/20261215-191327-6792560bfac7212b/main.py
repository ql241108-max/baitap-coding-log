def ss(ds):
  for i in range(len(ds)):
    for j in range(i,len(ds)):
      if ds[i]>ds[j]:
        ds[j],ds[i]=ds[i],ds[j]
  return ds
ds=list(map(int,input().split()))
print(*ss(ds))