a=input().split()
b={}
for i in a:
  chu,so=i.split(":")
  if chu not in b:
    b[chu]=so
  b[chu].append(so)
print(b)
