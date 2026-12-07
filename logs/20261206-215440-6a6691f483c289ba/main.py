a=list(map(int,input().split()))
b={}
for i in a:
  b[i]=b.get(i,1)+1
for chu,so in b.items():
  chu=list(chu)
  so=list(so)
print(chu)
