def tim(ds,x):
  dem=0
  kt=[]
  for i in ds:
    for j in ds:
      # if i+j==x:
      #   dem+=1
      if i+j==x and (i,j) not in kt:
        kt.append((i,j))
  return len(kt)
ds=list(map(int,input().split()))
x=int(input())
print(tim(ds,x))