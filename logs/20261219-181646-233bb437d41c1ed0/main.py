a,b=map(int,input().split())
so={1:31,2:29,0:30}
if b>12:
  print("invalid")
elif b==2 and a>28:
  print("invalid")
else:
  dem=a
  for i in range(1,b):
    if i==2:
      dem+=so[2]
    else:
      dem+=so[i%2]
  print(dem)
