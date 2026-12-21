n=int(input())
so=[]
for i in range(1,9):
  for j in range(i-1):
    a=(i**2)-(j**2)  
    so.append(a)
print(so)
# if n in a:
#   print("Yes")
# else:
#   print("NO")