
a=eval(input())
b=eval(input())
kq=[]
for i in b:
  m=[]
  for j in a:
    if i in range(j[0],j[1]+1):
      m.append(j[1]-j[0]+1)
  print(m)
  if m==[]:
    m=[-1]
  kq.append(min(m))
print(kq)
      