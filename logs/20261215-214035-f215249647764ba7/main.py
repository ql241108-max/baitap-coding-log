def tk(chu,a):
  dem=0
  chu=chu.split()
  for i in chu:
    if chu==a:
      dem+=1
    return i
chu=input()
a=input()
print(tk(chu,a))
      