n=int(input())
phia=input()
dss=[]
if phia=="L":
  i=1
  while len(dss)==n:
    if i%13==0:
      continue
    so.append(i)
    i=i+2
else:
  i=2
  while len(dss)==n:
    if i%13==0:
      continue
    so.append(i)
    i=i+2
print(dss[n-1])
    
    