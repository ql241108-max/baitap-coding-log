n=int(input())
phia=input()
dss=[]
if phia=="L":
  i=1
  while len((dss//2)+1)<n:
    if i%13==0:
      i=i+2
    else:
      dss.append(i)
      i=i+2
else:
  i=2
  while len(dss//2)<n:
    if i%13==0:
      i=i+2
    else:
      dss.append(i)
      i=i+2
print(i)
    
    