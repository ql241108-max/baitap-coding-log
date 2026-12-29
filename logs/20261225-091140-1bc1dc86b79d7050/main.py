a=list(map(int,input().split()))
b=a.copy()
b.sort()
l=[]
for i in range(2,len(a)):
  dem=0
  if b[i]-b[i-1]==1:
    for j in range(len(a)):
      if a[j]==b[i] or a[j]==b[i-1]:
        dem+=1
    l.append(dem)
    
print(max(dem))
      