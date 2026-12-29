a=eval(input())
b=eval(input())
kq={}
if a=={}:
  print(b)
elif b=={}:
  print(a)
else:
  for chu,so in a.items():
    for chub,sob in b.items():
      if chu==chub:
        kq[chu]=so+sob
      elif chu not in kq:
        kq[chu]=so
      else:
        kq[chub]=sob
  print(kq)