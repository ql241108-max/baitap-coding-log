a=list(input().split())
b={}
chu=[]
so=[]
for i in a:
  b[i]=b.get(i,0)+1
for key,val in b.items():
  chu.append(key)
  so.append(val)
print(max(so))
print(so)
