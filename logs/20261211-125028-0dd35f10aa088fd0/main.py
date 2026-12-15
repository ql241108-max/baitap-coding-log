n=int(input())
a={}
for i in range(n):
  b,c=input().split()
  a[b]=int(c)
k=int(input())
for key,so in a.items():
  if so < k:
    del a[key]
if a=={}:
  print("EMPTY")
else:
  for key,so in a.items():
    print(key,so)
    
  
  