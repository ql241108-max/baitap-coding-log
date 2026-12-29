a=list(map(int,input().split()))
for i in range(0,len(a),2):
  for j in range(i,len(a),2):
    if a[i]>a[j]:
      a[i],a[j]=a[j],a[i]
print(a)