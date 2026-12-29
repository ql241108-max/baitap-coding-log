def tim(ds,x):
  dem=0
  for i in range(len(ds)):
    for j in range(i,len(ds)):
      if ds[i]+ds[j]==x :
        dem+=1
        
  return len(kt)
ds=list(map(int,input().split()))
x=int(input())
print(tim(ds,x))