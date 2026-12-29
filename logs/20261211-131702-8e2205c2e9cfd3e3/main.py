n=int(input())
phia=input()
dss=[]
if n%2==0:
  n=n/2
else:
  n=n//2
if phia=="L":
  i=1
  while len(dss)<n:
    if i%13==0:
      i=i+2
    else:
      dss.append(i)
      i=i+2
else:
  i=2
  while len(dss)<n-1:
    if i%13==0:
      i=i+2
    else:
      dss.append(i)
      i=i+2
print(i)
    
    