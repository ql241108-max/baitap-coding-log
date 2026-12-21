n=int(input())
so=[]
for i in range(1,9):
  for j in range(i):
    a=(i**2)-(j**2)  
    so.append(a)
print(so,i,j)
if n in so:
  print("YES")
else:
  print("NO")