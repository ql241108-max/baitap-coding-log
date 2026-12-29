ds={}
xep=[]
chu=["A","B","C","D"]
for i in chu:
  a=input()
  ds[a]=i
  xep.append(a)
xep.sort()
for i in xep:
  print(ds[i],end=" ")
