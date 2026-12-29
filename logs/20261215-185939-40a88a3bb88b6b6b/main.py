def tk(ds,so):
  l,r=0,len(ds)-1
  while l<=r:
    m=(l+r)//2
    if m==so:
      return m
    elif m>so:
      r=m-1
    else:
      l=m+1
  return -1
ds=list(map(int,input().split()))
so=int(input())
so1=int(input())
print(tk(ds,so))
print(tk(ds,so))
    