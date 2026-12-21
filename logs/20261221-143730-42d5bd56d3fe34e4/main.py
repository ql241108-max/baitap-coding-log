n=int(input())
so=[]
for i in range(1,10000):
  for j in range(1,i):
    a=(i**2)-(j**2)  
    so.append(a)
if n in so:
  print("YES")
else:
  print("NO")