a=eval(input())
so=[]
sl=0
for i in a:
  if so==[]:
    so.append(i)
    sl=1
  elif i in so:
    sl+=1
  elif i not in so:
    sl-=1
  if sl==0:
    so=[]
print(so[0])
  