def tim(ds,so):
  dem=0
  for i in ds:
    for j in ds:
      if i+j==x:
        dem+=1
  return dem
ds=list(map(int,input().split()))
x=int(input())
print(tim(ds,so))