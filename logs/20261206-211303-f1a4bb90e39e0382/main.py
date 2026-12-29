a=eval(input())
b=eval(input())
kq={}
for chu,so in a.items():
  for chub,sob in b.items():
    if chu==chub:
      kq[chu]=so+sob
    elif chu not in kq:
      kq[chu]=so
    else:
      kq[chub]=sob
print(kq)