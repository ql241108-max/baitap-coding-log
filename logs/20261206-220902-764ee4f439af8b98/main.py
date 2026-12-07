a=input().split()
b={}
for i in a:
  b[i]=get(i,0)+1
print(max(b))
