def tk(ds,so):
  l,r=0,len(ds)-1
  while l<=r:
    m=(l+r)//2
    if ds[m]==so:
      return m+1
    elif ds[m]>so:
      r=m-1
    else:
      l=m+1
  return -1
ds=list(map(int,input().split()))
so=int(input())
print(tk(ds,so))
    