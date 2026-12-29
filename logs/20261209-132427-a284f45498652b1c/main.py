a=tuple(map(int,input().split()))
b=()
c=()
for i in a :
  if i%2==0:
    b+=(i,)
  else:
    c+=(i,)
print(b)
print(c)