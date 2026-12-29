a,b=map(int,input().split())
so={1:31,2:28,3:30}
if b>12:
  print("invalid")
elif b==2 and a>28:
  print("invalid")
else:
  print(so[1])
