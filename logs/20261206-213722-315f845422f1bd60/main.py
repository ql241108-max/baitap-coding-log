a=eval(input())
b=eval(input())
kq={}
if a=={}:
  print(b)
elif b=={}:
  print(a)
else:
  kq=a.copy()
  for so,chu in a.items():
    for sob,chub in b.items():
      if chu==chub:
        kq[chu]=so+sob
      else:
        kq[chub]=sob
  print(kq)
    
    