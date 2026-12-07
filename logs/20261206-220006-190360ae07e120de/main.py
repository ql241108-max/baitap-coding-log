a=list(input().split())
b={}
for i in a:
  b[i]=b.get(i,0)+1
print(b)
for chu,so in b.items():
  chu=list(chu)
  so=list(str(so))
print(chu)
