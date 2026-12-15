n=int(input())
phia=input()
dem=0
if n%2!=0 and phia=="L":
  n=n//2+1
elif n%2!=0 and phia=="R":
  n=n//2
else:
  n=n/2
if phia=="L":
  i=1
  while dem<n-1:
    if i%13==0:
      i+=2
      continue
    else:
      i+=2
      dem+=1
else:
  i=2
  while dem<n-1:
    if i%13==0:
      i+=2
    
      continue
    else:
      i+=2
      dem+=1
print(i)
  
    
  