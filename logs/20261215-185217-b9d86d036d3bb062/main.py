def tk(ds,so):
  l,r=0,len(ds)-1
  m=(l+r)//2
  while l<=r:
    if m==so:
      return m
    elif m>so:
      r=m-1
    else:
      l=m+1
ds=list(map(int,input().split()))
so=int(input())
print(tk(ds,so))
    