a=eval(input())
so=[]
sl=0
dem=0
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
for j in a:
  if j==so[0]:
    dem+=1
if dem>len(a)/2:
  print(so[0])
else:
  print("NOt found")
  