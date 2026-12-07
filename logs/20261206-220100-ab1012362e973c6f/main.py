a=list(input().split())
b={}
for i in a:
  b[i]=b.get(i,0)+1
for chu,so in b.items().split():
  chu=list(chu)
  so=list(str(so))
print(chu)
