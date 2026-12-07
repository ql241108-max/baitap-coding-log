a=list(input().split())
b={}
for i in a:
  b[i]=b.get(i,1)+1
for chu,so in b.items():
  chu=list(chu)
  so=list(str(so))
print(chu)
