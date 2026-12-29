a=eval(input())
kq=[]
for i in range(len(a)):
  dem=0
  for j in range(i+1,len(a)):
    if a[i]>a[j]:
      dem+=1
  kq.append(dem)
print(kq)